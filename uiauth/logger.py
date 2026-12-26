"""Default logger for FastAPI-UI-Auth package."""

import logging
import sys


CUSTOM_LOGGER: logging.Logger = logging.getLogger(__name__)


def get_logger() -> logging.Logger:
    """Creates and returns a logger with the specified name.

    Args:
        name (str): The name of the logger.

    Returns:
        logging.Logger: Configured logger instance.
    """
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.DEBUG)
    console_handler = logging.StreamHandler(sys.stdout)
    console_formatter = logging.Formatter(
        fmt="%(levelname)-9s %(message)s",
    )
    console_handler.setFormatter(fmt=console_formatter)
    logger.addHandler(hdlr=console_handler)
    return logger
