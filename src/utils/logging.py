import logging
import os
from datetime import datetime
from logging.handlers import TimedRotatingFileHandler

from fastapi.responses import JSONResponse

from src.config import Config

logging_handler = None
# Set the logging level and format
env_log_level = os.getenv(
    "LOG_LEVEL", "INFO"
)  # Default to INFO if the environment variable is not set

# Set the logging level based on the environment variable value
log_level = getattr(logging, env_log_level.upper(), logging.INFO)


def JSONErrorResponse(
    status_code: int, message: str, error: str = None, details: dict = None
):
    """
    Creates a standardized JSON error response.

    Parameters:
        status_code (int): HTTP status code for the response.
        message (str): User-friendly error message.
        error (str, optional): Technical error message, if available.
        details (dict, optional): Additional error details for debugging or context.

    Returns:
        JSONResponse: A FastAPI JSONResponse object with a standardized error format.
    """
    content = {
        "status": "error",
        "message": message,
        "error": error if error else "An error occurred",
    }

    if details:
        content["details"] = details

    return JSONResponse(status_code=status_code, content=content)


def get_logging_handler():
    """
    Create and retrieve the logging TimedRotatingFileHandler

    Returns: logging_handler (TimedRotatingFileHandler): The file handler for the logs.
    """
    global logging_handler
    if logging_handler is not None:
        return logging_handler

    # Get current date
    now = datetime.now()

    # Define log directory
    log_dir = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), f"logs/{Config.APP_NAME}"
    )
    # Create directory if it doesn't exist
    os.makedirs(log_dir, exist_ok=True)

    # Create log file path in the following format: %Y-%m-%d.log
    log_file = f"{log_dir}/{now.strftime('%Y-%m-%d')}.log"

    # Create handler
    logging_handler = TimedRotatingFileHandler(log_file, when="midnight")
    logging_handler.setLevel(log_level)
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    logging_handler.setFormatter(formatter)
    return logging_handler


def get_logger(name):
    """
    Get the logger for the given name, configured with the proper level and handler.

    Args: name (str): The name to use when creating the logger.

    Returns: logger (Logger): The configured logger.
    """
    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    logger.addHandler(get_logging_handler())
    return logger
