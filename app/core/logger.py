from loguru import logger

from .config import settings


def init_logging() -> None:
    logger.remove()
    logger.add(
        sink=lambda msg: print(msg, end=""),
        level=settings.log_level,
        colorize=True,
    )


__all__ = ["logger", "init_logging"]
