"""Unit tests for the standalone secret-scrubbing pre-filter (M1 secondary check)."""

import re


SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
]


def scrub_secrets(text: str) -> str:
    """Replace matched API keys/tokens with [REDACTED_SECRET]."""
    cleaned = text
    for pattern in SECRET_PATTERNS:
        cleaned = pattern.sub("[REDACTED_SECRET]", cleaned)
    return cleaned


def test_scrubs_seeded_api_keys():
    sample = (
        'OPENAI_API_KEY="sk-test1234567890abcdefghij"\n'
        'GITHUB_TOKEN="ghp_abc1234567890abcdefghijkl"\n'
        'GEMINI_KEY="AIzaSyDummyKey1234567890abcdef"\n'
    )
    out = scrub_secrets(sample)
    assert "sk-test1234567890abcdefghij" not in out
    assert "ghp_abc1234567890abcdefghijkl" not in out
    assert "AIzaSyDummyKey1234567890abcdef" not in out
    assert out.count("[REDACTED_SECRET]") == 3


def test_preserves_normal_fastapi_code():
    code = "from fastapi import FastAPI, Depends\napp = FastAPI(title='demo')\n"
    assert scrub_secrets(code) == code
