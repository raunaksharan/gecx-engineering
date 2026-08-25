import os

# Tests must never require a live Gemini API key. Any code path that would
# make a real network call is replaced with a deterministic fake in
# app/fakes.py; this only satisfies Settings() validation at import time.
os.environ.setdefault("GEMINI_API_KEY", "test-key-not-a-real-secret")
