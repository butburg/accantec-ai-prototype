FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        git \
        ffmpeg \
        libsndfile1 \
        build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml uv.lock README.md ./
RUN python -m pip install --no-cache-dir uv \
    && uv sync --frozen --no-dev

COPY . ./

EXPOSE 5001 8080

CMD ["/bin/sh", "-c", "uv run main.py & python -m http.server 8080 -d public -b 0.0.0.0"]
