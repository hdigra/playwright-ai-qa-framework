"""Structured logging helper for consistent local and CI/CD logs.

Owner: QA-003 — Liam O'Connor (Core Base Layer Engineer)
"""

from __future__ import annotations

import logging
import sys

import structlog

_CONFIGURED = False


def get_logger(name: str = "qa.framework") -> structlog.stdlib.BoundLogger:
    """Return a structured logger instance."""
    global _CONFIGURED
    if not _CONFIGURED:
        logging.basicConfig(
            format="%(message)s",
            stream=sys.stdout,
            level=logging.INFO,
        )
        structlog.configure(
            processors=[
                structlog.processors.TimeStamper(fmt="iso"),
                structlog.stdlib.add_log_level,
                structlog.processors.StackInfoRenderer(),
                structlog.dev.ConsoleRenderer(colors=False),
            ],
            wrapper_class=structlog.stdlib.BoundLogger,
            logger_factory=structlog.stdlib.LoggerFactory(),
            cache_logger_on_first_use=True,
        )
        _CONFIGURED = True
    return structlog.get_logger(name)
