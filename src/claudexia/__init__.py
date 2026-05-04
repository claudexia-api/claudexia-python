"""
Claudexia — Python SDK.

Drop-in wrapper around the official Anthropic Python SDK, pointed at
https://api.claudexia.tech/v1 by default.

Example:
    from claudexia import Claudexia

    client = Claudexia()  # reads CLAUDEXIA_API_KEY from env

    resp = client.messages.create(
        model="claude-sonnet-4.6",
        max_tokens=1024,
        messages=[{"role": "user", "content": "Hello, Claude"}],
    )

For OpenAI-compatible usage:
    from claudexia.openai_compat import OpenAI

    client = OpenAI()
    resp = client.chat.completions.create(...)
"""

from __future__ import annotations

import os
from typing import Any

from anthropic import Anthropic as _Anthropic

from .models import AllModels, ClaudeModels, GPTModels, Models  # noqa: F401

__version__ = "0.1.0"

CLAUDEXIA_BASE_URL = "https://api.claudexia.tech/v1"


class Claudexia(_Anthropic):
    """
    Claudexia client — same interface as ``anthropic.Anthropic``.

    Reads ``CLAUDEXIA_API_KEY`` (falls back to ``ANTHROPIC_API_KEY``)
    from the environment by default.
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        **kwargs: Any,
    ) -> None:
        api_key = (
            api_key
            or os.environ.get("CLAUDEXIA_API_KEY")
            or os.environ.get("ANTHROPIC_API_KEY")
        )
        if not api_key:
            raise ValueError(
                "Claudexia: missing API key. "
                "Pass `api_key=` or set the CLAUDEXIA_API_KEY env var.",
            )

        super().__init__(
            api_key=api_key,
            base_url=base_url or CLAUDEXIA_BASE_URL,
            **kwargs,
        )


__all__ = [
    "AllModels",
    "CLAUDEXIA_BASE_URL",
    "ClaudeModels",
    "Claudexia",
    "GPTModels",
    "Models",
    "__version__",
]
