"""
OpenAI-compatible client pointed at Claudexia.

Use this when your existing code talks to the OpenAI Chat Completions
API and you want to call Claude/GPT through Claudexia without changing
the call sites.

Example:
    from claudexia.openai_compat import OpenAI

    client = OpenAI()  # reads CLAUDEXIA_API_KEY from env

    resp = client.chat.completions.create(
        model="claude-sonnet-4.6",
        messages=[{"role": "user", "content": "Hi"}],
    )
"""

from __future__ import annotations

import os
from typing import Any

from openai import OpenAI as _OpenAI

from . import CLAUDEXIA_BASE_URL


class OpenAI(_OpenAI):
    """OpenAI-compatible client pointed at api.claudexia.tech."""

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
            or os.environ.get("OPENAI_API_KEY")
        )
        if not api_key:
            raise ValueError(
                "Claudexia OpenAI: missing API key. "
                "Pass `api_key=` or set the CLAUDEXIA_API_KEY env var.",
            )

        super().__init__(
            api_key=api_key,
            base_url=base_url or CLAUDEXIA_BASE_URL,
            **kwargs,
        )


__all__ = ["OpenAI"]
