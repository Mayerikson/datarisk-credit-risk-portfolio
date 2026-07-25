"""
logger.py

Centralized logging configuration using loguru.

Author: Data Science Team
Project: Datarisk Credit Risk Scoring
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

from loguru import logger

from src.utils.config import PROJECT_ROOT, get_config


def setup_logger(
    level: Optional[str] = None,
    log_to_file: bool = True,
    log_filename: str = "pipeline.log",
) -> None:
    """Configure the global loguru logger.

    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR). If None, uses config.
        log_to_file: Whether to also write logs to a file.
        log_filename: Name of the log file inside the logs directory.
    """
    cfg = get_config()
    level = level or cfg.logging.level
    fmt = cfg.logging.format

    # Remove default handler
    logger.remove()

    # Console handler
    logger.add(
        sys.stderr,
        level=level,
        format=fmt,
        colorize=True,
        backtrace=True,
        diagnose=True,
    )

    if log_to_file:
        logs_dir = PROJECT_ROOT / cfg.paths.logs
        logs_dir.mkdir(parents=True, exist_ok=True)
        log_path = logs_dir / log_filename

        logger.add(
            log_path,
            level=level,
            format=fmt,
            rotation="10 MB",
            retention="30 days",
            compression="zip",
            enqueue=True,
        )

    logger.info("Logger initialized | level={} | project={}", level, cfg.project.name)


def get_logger():
    """Return the configured loguru logger instance."""
    return logger
