import logging
import json
import socket
import os
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

LOG_DIR = os.getenv("LOG_DIR", "logs")  # default log directory
ENV = os.getenv("ENV", "development")  # default to development

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            "hostname": socket.gethostname(),
        }
        return json.dumps(log_record)

def get_logger(name: str, level=logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        if ENV == "development":
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                fmt="%(asctime)s %(levelname)s [%(name)s] %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
        else:
            os.makedirs(LOG_DIR, exist_ok=True)
            log_path = os.path.join(LOG_DIR, f"{name}.log")
            handler = logging.FileHandler(log_path)
            formatter = JsonFormatter()

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    logger.propagate = False
    return logger
