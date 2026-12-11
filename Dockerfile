FROM debian:bookworm-slim

COPY --from=ghcr.io/astral-sh/uv:0.13.14 /uv /usr/local/bin/uv

# Shared libraries required by opencv-python
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

ENV UV_LINK_MODE=copy \
    UV_PYTHON_INSTALL_DIR=/opt/python \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app

# uv downloads Python 3.9.12 (pinned in .python-version) and installs the locked dependencies
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-install-project

COPY main.py morse_code.py NetflixLogoPos.json ./
COPY assets/StrangerThings4.mp4 assets/

ENTRYPOINT ["python", "main.py", "--headless"]
