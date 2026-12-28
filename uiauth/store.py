import hashlib
import logging
import sqlite3
import time
from contextlib import contextmanager

from uiauth import models


@contextmanager
def _connect():
    """Context manager for SQLite connection with WAL mode enabled.

    Yields:
        sqlite3.Connection: The SQLite connection.
    """
    # autocommit; WAL + busy timeout makes this safe across worker processes
    conn = sqlite3.connect(models.params.db_path, timeout=10, isolation_level=None)
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        yield conn
    finally:
        conn.close()


def _hash(token: str) -> str:
    """Hash a token using SHA-256.

    Args:
        token: The token to hash.

    Returns:
        str:
        The hashed token.
    """
    # tokens are stored hashed, so a leaked DB file doesn't leak live sessions
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def clear(retain_failures: bool) -> None:
    """Clear existing tables.

    Args:
        retain_failures: Boolean flag to retain "failures" table.
    """
    with _connect() as conn:
        conn.execute("DROP TABLE IF EXISTS sessions")
        if not retain_failures:
            conn.execute("DROP TABLE IF EXISTS failures")


def init() -> None:
    """Create tables (idempotent, safe to call from every worker)."""
    with _connect() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS sessions "
            "(token TEXT PRIMARY KEY, expires_at REAL NOT NULL)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS failures "
            "(key TEXT PRIMARY KEY, count INTEGER NOT NULL, updated_at REAL NOT NULL)"
        )


def purge() -> None:
    """Purge expired sessions and old failure records."""
    with _connect() as conn:
        conn.execute("DELETE FROM sessions WHERE expires_at < unixepoch()")
        conn.execute(
            "DELETE FROM failures WHERE updated_at < unixepoch() - ?",
            (models.params.failure_ttl,),
        )


def add_session(
    token: str,
    ttl: int,
    max_sessions: int | None = None,
    logger: logging.Logger | None = None,
) -> int:
    """Add a session with a time-to-live (TTL).

    Args:
        token: The session token to add.
        ttl: Time-to-live in seconds.
        max_sessions: Maximum number of concurrent sessions allowed.
            If set, the oldest session(s) will be deleted when this limit
            is exceeded before adding the new session.
        logger: Custom logger to log the number of sessions deleted.

    Returns:
        int:
        Returns the expiration timestamp that was stored in the database.
    """
    purge()
    with _connect() as conn:
        if max_sessions is not None:
            # Delete the oldest sessions if we'd exceed the max_sessions limit
            current_count = conn.execute(
                "SELECT count(*) FROM sessions WHERE expires_at > unixepoch()"
            ).fetchone()[0]
            if current_count >= max_sessions:
                if logger:
                    logger.info(
                        "Max sessions exceeded (%d >= %d), deleting oldest session(s)",
                        current_count,
                        max_sessions,
                        max_sessions,
                    )
                # Delete the oldest session(s) to make room
                # We need to delete enough sessions so current_count - deleted < max_sessions
                # Delete (current_count - max_sessions + 1) sessions to ensure room
                sessions_to_delete = current_count - max_sessions + 1
                conn.execute(
                    "DELETE FROM sessions WHERE rowid IN ("
                    "SELECT rowid FROM sessions "
                    "WHERE expires_at > unixepoch() "
                    "ORDER BY expires_at ASC LIMIT ?"
                    ")",
                    (sessions_to_delete,),
                )
        expires_at = int(time.time()) + ttl
        conn.execute(
            "INSERT OR REPLACE INTO sessions (token, expires_at) VALUES (?, ?)",
            (_hash(token), expires_at),
        )
        return expires_at


def session_valid(token: str) -> bool:
    """Check if a session token is valid (exists and not expired).

    Args:
        token: The session token to check.

    Returns:
        bool: True if the session token is valid, False otherwise.
    """
    with _connect() as conn:
        row = conn.execute(
            "SELECT expires_at FROM sessions WHERE token = ?", (_hash(token),)
        ).fetchone()
    return bool(row and row[0] > time.time())


def delete_session(token: str) -> None:
    """Delete a session token.

    Args:
        token: The session token to delete.
    """
    with _connect() as conn:
        conn.execute("DELETE FROM sessions WHERE token = ?", (_hash(token),))


def record_failure(key: str) -> int:
    """Record a failed attempt and return the current count.

    Args:
        key: The key for which to record the failure.

    Returns:
        int:
        The current failure count for the given key.
    """
    with _connect() as conn:
        conn.execute(
            "DELETE FROM failures WHERE key = ? AND updated_at < unixepoch() - ?",
            (key, models.params.failure_ttl),
        )
        conn.execute(
            "INSERT INTO failures (key, count, updated_at) VALUES (?, 1, unixepoch()) "
            "ON CONFLICT(key) DO UPDATE SET count = count + 1, updated_at = excluded.updated_at",
            (key,),
        )
        return conn.execute(
            "SELECT count FROM failures WHERE key = ?", (key,)
        ).fetchone()[0]


def reset_failures(key: str) -> None:
    """Reset the failure count for a given key.

    Args:
        key: The key for which to reset the failure count.
    """
    with _connect() as conn:
        conn.execute("DELETE FROM failures WHERE key = ?", (key,))
