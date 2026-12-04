"""Thin wrapper around the OpenAI chat API: JSON answers, optional image, disk cache, usage counters."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import sys
import threading
from pathlib import Path

from .config import LANGUAGES


class LLM:
    """OpenAI client that returns parsed JSON, caches answers on disk, and counts calls and tokens."""
    def __init__(self, model: str, language: str = "en", cache_dir: Path | None = None):
        from openai import OpenAI

        self.language_note = (
            ""
            if language == "en"
            else f"\n\nWrite all free-text values in {LANGUAGES[language]}. Keep JSON keys, enum values, "
            "technical terms, series names, and verbatim quotes in the original English."
        )

        if not os.environ.get("OPENAI_API_KEY"):
            sys.exit("OPENAI_API_KEY is not set. See README.md (Setup).")
        self.client = OpenAI()
        self.model = model
        self.cache_dir = cache_dir
        self.lock = threading.Lock()  # figures are checked in parallel threads
        self.calls = 0
        self.cached = 0
        self.tokens_in = 0
        self.tokens_out = 0

    def json(self, system: str, user_text: str, image: Path | None = None, model: str | None = None) -> dict:
        """Send one request (optionally with an image) and return the JSON object the model answers with."""
        model = model or self.model
        image_bytes = image.read_bytes() if image is not None else b""

        # Same model, prompt, and image give the cached answer: re-running a paper costs nothing.
        cache_file = None
        if self.cache_dir:
            digest = hashlib.sha256()
            for part in (model.encode(), system.encode(), user_text.encode(), image_bytes):
                digest.update(len(part).to_bytes(8, "big") + part)
            cache_file = self.cache_dir / f"{digest.hexdigest()}.json"
            if cache_file.exists():
                with self.lock:
                    self.cached += 1
                return json.loads(cache_file.read_text(encoding="utf-8"))

        content: list[dict] = [{"type": "text", "text": user_text}]
        if image is not None:
            encoded = base64.b64encode(image_bytes).decode()
            content.append(
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{encoded}", "detail": "high"}}
            )
        messages = [{"role": "system", "content": system}, {"role": "user", "content": content}]
        last_error: Exception | None = None
        for _ in range(2):
            response = self.client.chat.completions.create(
                model=model, messages=messages, response_format={"type": "json_object"}
            )
            with self.lock:
                self.calls += 1
                if response.usage:
                    self.tokens_in += response.usage.prompt_tokens
                    self.tokens_out += response.usage.completion_tokens
            try:
                result = json.loads(response.choices[0].message.content or "")
            except json.JSONDecodeError as error:
                last_error = error
                continue
            if cache_file:
                cache_file.parent.mkdir(parents=True, exist_ok=True)
                cache_file.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
            return result
        raise RuntimeError(f"Model did not return valid JSON: {last_error}")
