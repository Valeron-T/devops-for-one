import logging
import sys
import os
from pythonjsonlogger import jsonlogger
from dotenv import load_dotenv

load_dotenv()

def setup_logger(name: str = "app", level: int = logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if logger.hasHandlers():
        return logger

    env = os.getenv("APP_ENV", "dev")
    print(env)

    # Formatters
    if env == "prod":
        formatter = jsonlogger.JsonFormatter('%(asctime)s %(levelname)s %(name)s %(message)s')
    else:
        formatter = logging.Formatter('[%(asctime)s] %(levelname)s in %(name)s: %(message)s')

    # Stdout handler
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    # File handler
    if env == "prod":
        log_dir = "/app/logs"
        log_file_path = os.path.join(log_dir, "stdout.log")
        os.makedirs(log_dir, exist_ok=True)
        try:
            file_handler = logging.FileHandler(log_file_path)
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
        except PermissionError:
            logger.warning("Permission denied for writing to log file at %s", log_file_path)

    return logger
