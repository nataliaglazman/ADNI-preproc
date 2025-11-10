import logging
import os

def init_logger(log_file: str, level=logging.INFO):
    """
    Initialize and return a logger that writes both to console and to a file.

    Args:
        log_file (str): Path to the log file.
        level (int, optional): Logging level (default: logging.INFO).

    Returns:
        logging.Logger: Configured logger instance.
    """

    # Ensure directory exists
    log_dir = os.path.dirname(log_file)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir, exist_ok=True)

    # Create logger
    logger = logging.getLogger(__name__)
    logger.setLevel(level)
    logger.propagate = False  # prevent duplicate logs if root logger is configured

    # If handlers already exist (e.g., when re-running notebooks), clear them
    if logger.hasHandlers():
        logger.handlers.clear()

    # --- File handler ---
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(level)
    file_formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(file_formatter)

    # --- Console handler ---
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_formatter = logging.Formatter("[%(levelname)s] %(message)s")
    console_handler.setFormatter(console_formatter)

    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    # Log start message
    logger.info(f"Logger initialized. Writing to: {os.path.abspath(log_file)}")

    return logger
