# This Dockerfile sets up a FastAPI application environment using Python 3.13 on Alpine Linux.
# 1. Uses the official Python 3.13-alpine image as the base.
FROM python:3.13-alpine
# 2. Sets the working directory to /code.
WORKDIR /code
# 3. Copies the requirements.txt file into the container.
COPY ./requirements.txt /code/requirements.txt
# 4. Installs Python dependencies from requirements.txt without caching.
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt
# 5. Copy .env file into the container
COPY .env /code/.env
# 6. Copies the application source code into /code/app.
COPY . /code/fastapi_app
# 7. Sets the default command to run the FastAPI application on port 80.
CMD ["fastapi", "run", "fastapi_app/main.py", "--port", "8000"]

# The log file /var/log/fastapi_app/app.log can be mounted to ~/log/ on the host using a Docker volume.
# Example docker run command:
# docker run -v ~/log/:/var/logs/fastapi_app/ <image_name>