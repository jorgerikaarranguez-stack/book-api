# Start from a small Linux system that already has Python
FROM python:3.14-slim

WORKDIR /code

# Install the tools first, so later builds are faster
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the API and its tests
COPY app ./app
COPY tests ./tests

# The pipeline fills this in, so we can tell which version is online
ARG APP_VERSION=local
ENV APP_VERSION=$APP_VERSION

# Start the API. The hosting service chooses the port using PORT.
CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000} --header X-App-Version:${APP_VERSION}"]