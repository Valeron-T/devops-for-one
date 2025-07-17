from fastapi import FastAPI
from fastapi_app.utils.logger import setup_logger

app = FastAPI()
logger = setup_logger()

@app.get("/")
def read_root():
    logger.info("Root endpoint accessed", extra={"event": "some_extra_info"})
    return {"message": "API is running"}


@app.get("/error")
def error_demo():
    try:
        raise Exception("Demo error")
    except Exception as e:
        logger.error("Root endpoint accessed", exc_info=True, extra={"event": "some_extra_info"})
    return {"message": "Error endpoint called"}