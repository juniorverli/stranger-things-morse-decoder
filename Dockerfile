FROM python:3.14-slim-bookworm

COPY --from=ghcr.io/astral-sh/uv:0.13.14 /uv /usr/local/bin/uv

# Shared libraries required by opencv-python
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

ENV UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# The base image provides the Python 3.14 interpreter that .python-version pins.
# UV_PYTHON_DOWNLOADS=never makes uv use that interpreter instead of downloading one.
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project

COPY main.py morse_code.py NetflixLogoPos.json ./
COPY assets/StrangerThings4.mp4 assets/

ENTRYPOINT ["python", "main.py", "--headless"]
