import requests

from logutils import get_logger

logger = get_logger("healthcheck")

services = {
    "up_api": "https://www.google.com",
    "down_api": "http://localhost:8000/health",
}

def check_service(name, url):
    try:
        response = requests.get(url, timeout=5)
        if response.ok:
            logger.info(f"{name} is UP: {response.status_code}")
        else:
            logger.warning(f"{name} is DOWN: {response.status_code}")
    except Exception as e:
        logger.exception(f"{name} check failed: {str(e)}")

if __name__ == "__main__":
    for name, url in services.items():
        check_service(name, url)
