"""Logging setup. Call configure_logging() once at process start."""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler

from src.config import settings

_CONFIGURED = False


def configure_logging() -> logging.Logger:
    """Configure root logging to console + rotating file. Idempotent."""
    global _CONFIGURED
    logger = logging.getLogger()
    if _CONFIGURED:
        return logger

    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logger.setLevel(level)

    fmt = logging.Formatter(
        "%(asctime)s %(levelname)-8s %(name)s: %(message)s"
    )

    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)

    log_dir = settings.resolve(settings.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    file_handler = RotatingFileHandler(
        log_dir / "app.log", maxBytes=5_000_000, backupCount=3, encoding="utf-8"
    )
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    _CONFIGURED = True
    return logger
