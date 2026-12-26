import logging
import time

import pytest
from fastapi import FastAPI, status
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.routing import APIRoute, APIWebSocketRoute
from starlette.testclient import TestClient

import uiauth
from tests.conftest import TEST_PASSWORD, TEST_USERNAME, build_credentials
from uiauth import models, store
from uiauth.enums import APIEndpoints
from uiauth.service import FastAPIUIAuth


def protected_endpoint(_: Request) -> HTMLResponse:
    return HTMLResponse("<h1>Protected</h1>", status_code=status.HTTP_200_OK)


@pytest.fixture
def base_app():
    return FastAPI()


@pytest.fixture
def protected_route():
    return APIRoute(path="/protected", endpoint=protected_endpoint)


@pytest.fixture
def auth_app():
    _app = FastAPI()
    FastAPIUIAuth(
        app=_app,
        routes=APIRoute(path="/protected", endpoint=protected_endpoint),
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
        session_timeout=300,
    )
    return _app


@pytest.fixture
def client(auth_app):
    return TestClient(auth_app, raise_server_exceptions=False, follow_redirects=False)


# ---------------------------------------------------------------------------
# __init__ validation
# ---------------------------------------------------------------------------


def test_init_valid(base_app, protected_route):
    auth = FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
    )
    assert auth.session_timeout == 300


def test_init_custom_timeout(base_app, protected_route):
    auth = FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
        session_timeout=60,
    )
    assert auth.session_timeout == 60


def test_init_timeout_boundary_passes(base_app, protected_route):
    auth = FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
        session_timeout=30,
    )
    assert auth.session_timeout == 30


def test_init_missing_credentials_raises(base_app, protected_route, monkeypatch):
    for var in ("USERNAME", "PASSWORD", "USER", "PASS", "user", "pass"):
        monkeypatch.delenv(var, raising=False)
    # Pydantic v2 raises ValidationError (ValueError) before the assert fires;
    # either way the init must fail when no credentials can be resolved.
    with pytest.raises((AssertionError, ValueError)):
        FastAPIUIAuth(
            app=base_app, routes=protected_route, username=None, password=None
        )


def test_init_not_fastapi_app_raises(protected_route):
    with pytest.raises(AssertionError, match="FastAPI"):
        FastAPIUIAuth(
            app=object(),
            routes=protected_route,
            username=TEST_USERNAME,
            password=TEST_PASSWORD,
        )


def test_init_single_apiwebsocketroute(base_app):
    async def ws_endpoint(websocket):
        await websocket.accept()

    auth = FastAPIUIAuth(
        app=base_app,
        routes=APIWebSocketRoute(path="/ws", endpoint=ws_endpoint),
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
    )
    assert len(auth.routes) == 1


def test_init_list_of_routes(base_app):
    def endpoint2(_: Request) -> JSONResponse:
        return JSONResponse({"ok": True})

    routes = [
        APIRoute(path="/a", endpoint=protected_endpoint),
        APIRoute(path="/b", endpoint=endpoint2),
    ]
    auth = FastAPIUIAuth(
        app=base_app,
        routes=routes,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
    )
    assert len(auth.routes) == 2


def test_init_empty_routes_list_raises(base_app):
    with pytest.raises(AssertionError, match="No endpoints"):
        FastAPIUIAuth(
            app=base_app,
            routes=[],
            username=TEST_USERNAME,
            password=TEST_PASSWORD,
        )


def test_init_invalid_route_type_raises(base_app):
    with pytest.raises(ValueError, match="Routes must be"):
        FastAPIUIAuth(
            app=base_app,
            routes="/not-a-route",
            username=TEST_USERNAME,
            password=TEST_PASSWORD,
        )


def test_init_invalid_route_in_list_raises(base_app):
    with pytest.raises(AssertionError):
        FastAPIUIAuth(
            app=base_app,
            routes=["/not-a-route"],
            username=TEST_USERNAME,
            password=TEST_PASSWORD,
        )


def test_init_fallback_path_without_slash_raises(base_app, protected_route):
    with pytest.raises(AssertionError, match="Fallback path"):
        FastAPIUIAuth(
            app=base_app,
            routes=protected_route,
            username=TEST_USERNAME,
            password=TEST_PASSWORD,
            fallback=uiauth.Fallback(path="no-slash"),
        )


def test_init_custom_fallback(base_app, protected_route):
    FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
        fallback=uiauth.Fallback(button="GO BACK", path="/home"),
    )
    assert models.params.fallback.button == "GO BACK"
    assert models.params.fallback.path == "/home"


def test_init_custom_logger(base_app, protected_route):
    custom = logging.getLogger("test_custom_logger")
    FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
        custom_logger=custom,
    )
    from uiauth import logger

    assert logger.CUSTOM_LOGGER is custom


def test_init_invalid_custom_logger_raises(base_app, protected_route):
    with pytest.raises(AssertionError, match="logging.Logger"):
        FastAPIUIAuth(
            app=base_app,
            routes=protected_route,
            username=TEST_USERNAME,
            password=TEST_PASSWORD,
            custom_logger="not-a-logger",
        )


# ---------------------------------------------------------------------------
# Route registration
# ---------------------------------------------------------------------------


def test_all_auth_routes_registered(auth_app):
    paths = {r.path for r in auth_app.routes if hasattr(r, "path")}
    assert APIEndpoints.fastapi_login in paths
    assert APIEndpoints.fastapi_logout in paths
    assert APIEndpoints.fastapi_verify_login in paths
    assert APIEndpoints.fastapi_session in paths
    assert APIEndpoints.fastapi_error in paths
    assert "/protected" in paths


def test_conflicting_route_removed_and_reregistered():
    """A route already on the app should be removed and re-added with auth dependency."""
    _app = FastAPI()
    _app.routes.append(APIRoute(path="/protected", endpoint=protected_endpoint))
    original_count = sum(
        1 for r in _app.routes if hasattr(r, "path") and r.path == "/protected"
    )
    assert original_count == 1

    FastAPIUIAuth(
        app=_app,
        routes=APIRoute(path="/protected", endpoint=protected_endpoint),
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
    )
    final_count = sum(
        1 for r in _app.routes if hasattr(r, "path") and r.path == "/protected"
    )
    assert final_count == 1


# ---------------------------------------------------------------------------
# _verify_auth integration
# ---------------------------------------------------------------------------


def test_verify_auth_valid_returns_redirect_url(client):
    creds = build_credentials(TEST_USERNAME, TEST_PASSWORD)
    response = client.post(
        APIEndpoints.fastapi_verify_login,
        headers={"Authorization": f"Bearer {creds}"},
        cookies={"X-Requested-By": "/protected"},
    )
    assert response.status_code == 200
    assert response.json()["redirect_url"] == "/protected"


def test_verify_auth_valid_sets_session_cookie(client):
    creds = build_credentials(TEST_USERNAME, TEST_PASSWORD)
    response = client.post(
        APIEndpoints.fastapi_verify_login,
        headers={"Authorization": f"Bearer {creds}"},
        cookies={"X-Requested-By": "/protected"},
    )
    assert "session_token" in response.cookies


def test_verify_auth_stores_session_server_side(client):
    creds = build_credentials(TEST_USERNAME, TEST_PASSWORD)
    response = client.post(
        APIEndpoints.fastapi_verify_login,
        headers={"Authorization": f"Bearer {creds}"},
        cookies={"X-Requested-By": "/protected"},
    )
    token = response.cookies.get("session_token")
    assert store.session_valid(token)
    with store._connect() as conn:
        (expires_at,) = conn.execute("SELECT expires_at FROM sessions").fetchone()
    assert expires_at > time.time()


def test_verify_auth_missing_x_requested_by_returns_417(client):
    creds = build_credentials(TEST_USERNAME, TEST_PASSWORD)
    response = client.post(
        APIEndpoints.fastapi_verify_login,
        headers={"Authorization": f"Bearer {creds}"},
    )
    assert response.status_code == 417


def test_verify_auth_invalid_credentials_returns_401(client):
    creds = build_credentials(TEST_USERNAME, "wrong-password")
    response = client.post(
        APIEndpoints.fastapi_verify_login,
        headers={"Authorization": f"Bearer {creds}"},
        cookies={"X-Requested-By": "/protected"},
    )
    assert response.status_code == 401


def test_verify_auth_missing_authorization_returns_401(client):
    # When no Authorization header is provided, authorization=None reaches
    # verify_login which calls raise_error → 401 Unauthorized
    response = client.post(
        APIEndpoints.fastapi_verify_login,
        cookies={"X-Requested-By": "/protected"},
    )
    assert response.status_code == 401


# ---------------------------------------------------------------------------
# Protected route access
# ---------------------------------------------------------------------------


def test_protected_route_without_session_redirects(client):
    response = client.get("/protected")
    assert response.status_code in (302, 307)
    assert APIEndpoints.fastapi_login in response.headers.get("location", "")


def test_protected_route_with_valid_session_returns_200(auth_app):
    """Full login → access flow."""
    _client = TestClient(
        auth_app, raise_server_exceptions=False, follow_redirects=False
    )
    creds = build_credentials(TEST_USERNAME, TEST_PASSWORD)

    verify_response = _client.post(
        APIEndpoints.fastapi_verify_login,
        headers={"Authorization": f"Bearer {creds}"},
        cookies={"X-Requested-By": "/protected"},
    )
    assert verify_response.status_code == 200
    session_token = verify_response.cookies.get("session_token")
    assert session_token

    protected_response = _client.get(
        "/protected", cookies={"session_token": session_token}
    )
    assert protected_response.status_code == 200


def test_protected_route_with_expired_session_redirects(auth_app):
    _client = TestClient(
        auth_app, raise_server_exceptions=False, follow_redirects=False
    )
    store.add_session("stale-token", -1)
    response = _client.get("/protected", cookies={"session_token": "stale-token"})
    assert response.status_code in (302, 307)
    assert APIEndpoints.fastapi_session in response.headers.get("location", "")


def test_multiple_logins_create_independent_sessions(auth_app):
    """Two logins (e.g. two users behind one NAT) must not knock each other out."""
    _client = TestClient(
        auth_app, raise_server_exceptions=False, follow_redirects=False
    )
    creds = build_credentials(TEST_USERNAME, TEST_PASSWORD)
    tokens = []
    for _ in range(2):
        resp = _client.post(
            APIEndpoints.fastapi_verify_login,
            headers={"Authorization": f"Bearer {creds}"},
            cookies={"X-Requested-By": "/protected"},
        )
        tokens.append(resp.cookies.get("session_token"))
    assert tokens[0] != tokens[1]
    assert all(store.session_valid(t) for t in tokens)


def test_session_is_valid_across_app_instances():
    """Simulates two uvicorn workers: log in via one app, get served by another."""

    def build() -> TestClient:
        _app = FastAPI()
        FastAPIUIAuth(
            app=_app,
            routes=APIRoute(path="/protected", endpoint=protected_endpoint),
            username=TEST_USERNAME,
            password=TEST_PASSWORD,
            session_timeout=300,
        )
        return TestClient(_app, raise_server_exceptions=False, follow_redirects=False)

    worker_a, worker_b = build(), build()
    creds = build_credentials(TEST_USERNAME, TEST_PASSWORD)
    login = worker_a.post(
        APIEndpoints.fastapi_verify_login,
        headers={"Authorization": f"Bearer {creds}"},
        cookies={"X-Requested-By": "/protected"},
    )
    token = login.cookies.get("session_token")
    response = worker_b.get("/protected", cookies={"session_token": token})
    assert response.status_code == 200


def test_init_creates_database(base_app, protected_route):
    FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
    )
    assert models.params.db_path.exists()


def test_init_trusted_proxies(base_app, protected_route):
    FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
        trusted_proxies=["10.0.0.5"],
    )
    assert models.params.trusted_proxies == {"10.0.0.5"}


def test_init_trusted_proxies_default_empty(base_app, protected_route):
    FastAPIUIAuth(
        app=base_app,
        routes=protected_route,
        username=TEST_USERNAME,
        password=TEST_PASSWORD,
    )
    assert models.params.trusted_proxies == set()
