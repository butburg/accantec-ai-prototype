#!/usr/bin/env python3
"""
Small OpenAI-compatible Chat Completions response-time test.

Edit the CONFIG section below, then run:

    python3 test_api_response_time.py
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

# =========================
# CONFIG: edit these values or set them in .env
# =========================

# Preferred .env variables:
# SBX_API_OPENAI_URL=https://your-openai-compatible-host.example.com
# SBX_API_OPENAI_AUTH=your_api_key_here
API_BASE_URL = ""
API_KEY = ""

MODEL = "gpt-4o"
TEST_MESSAGE = "Reply with one short sentence: API response test successful."

TIMEOUT_SECONDS = 60


# OpenWebUI-style extra request options for API type: chat completions.
# Keep or adjust these to match your OpenWebUI model/settings behavior.
PAYLOAD = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": "You are a concise assistant.",
        },
        {
            "role": "user",
            "content": TEST_MESSAGE,
        },
    ],
    "stream": False,
    #"temperature": 0.2,
    "top_p": 1,
    "max_completion_tokens": 80,
    "frequency_penalty": 0,
    "presence_penalty": 0,
    #"metadata": {
    #    "source": "openwebui-response-time-test",
    #},
}


def load_dotenv(path: Path) -> None:
    if not path.exists():
        return

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'\"")

        if key and key not in os.environ:
            os.environ[key] = value


def build_chat_completions_url(base_url: str) -> str:
    base_url = base_url.rstrip("/")
    if base_url.endswith("/v1/chat/completions"):
        return base_url
    if base_url.endswith("/chat/completions"):
        return base_url
    if base_url.endswith("/v1"):
        return f"{base_url}/chat/completions"
    return f"{base_url}/v1/chat/completions"


def extract_answer(response_body: dict) -> str:
    try:
        message = response_body["choices"][0]["message"]
        return str(message.get("content", "")).strip()
    except (KeyError, IndexError, TypeError):
        return ""


def main() -> int:
    load_dotenv(Path(__file__).resolve().parent / ".env")

    api_base_url = os.getenv("SBX_API_OPENAI_URL") or API_BASE_URL
    api_key = os.getenv("SBX_API_OPENAI_AUTH") or API_KEY

    if not api_base_url or not api_key:
        print("Missing API config.")
        print("Set SBX_API_OPENAI_URL and SBX_API_OPENAI_AUTH in .env, or edit the top config.")
        return 1

    url = build_chat_completions_url(api_base_url)
    body = json.dumps(PAYLOAD).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "OpenWebUI-response-time-test/1.0",
        },
    )

    print(f"POST {url}")
    print(f"model: {PAYLOAD['model']}")
    print(f"message: {TEST_MESSAGE!r}")
    print()

    start = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            raw_response = response.read()
            status = response.status
    except urllib.error.HTTPError as error:
        elapsed = time.perf_counter() - start
        error_body = error.read().decode("utf-8", errors="replace")
        print(f"status: {error.code}")
        print(f"elapsed: {elapsed:.3f}s")
        print("error response:")
        print(error_body)
        return 1
    except urllib.error.URLError as error:
        elapsed = time.perf_counter() - start
        print("request failed")
        print(f"elapsed: {elapsed:.3f}s")
        print(f"reason: {error.reason}")
        return 1

    elapsed = time.perf_counter() - start
    text_response = raw_response.decode("utf-8", errors="replace")

    try:
        parsed = json.loads(text_response)
    except json.JSONDecodeError:
        print(f"status: {status}")
        print(f"elapsed: {elapsed:.3f}s")
        print("raw response:")
        print(text_response)
        return 0

    answer = extract_answer(parsed)
    usage = parsed.get("usage", {})

    print(f"status: {status}")
    print(f"elapsed: {elapsed:.3f}s")
    if usage:
        print(f"usage: {json.dumps(usage, ensure_ascii=False)}")
    print()
    print("answer:")
    print(answer or json.dumps(parsed, indent=2, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
