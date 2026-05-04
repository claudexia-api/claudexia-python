"""
Model identifiers supported by Claudexia.

IDs are identical to the official upstream IDs (Anthropic / OpenAI),
so existing code keeps working when you swap the base URL.

See live pricing: https://claudexia.tech/#pricing
"""

from __future__ import annotations

from typing import Final


class Models:
    """Model ID constants. Use as ``Models.ClaudeSonnet_4_6``."""

    # Claude — Anthropic
    ClaudeOpus_4_7: Final = "claude-opus-4.7"
    ClaudeOpus_4_6: Final = "claude-opus-4.6"
    ClaudeOpus_4_5: Final = "claude-opus-4.5"
    ClaudeSonnet_4_6: Final = "claude-sonnet-4.6"
    ClaudeSonnet_4_5: Final = "claude-sonnet-4.5"
    ClaudeHaiku_4_5: Final = "claude-haiku-4.5"

    # GPT — OpenAI
    GPT_5_5: Final = "gpt-5.5"
    GPT_5_4: Final = "gpt-5.4"


ClaudeModels: Final = (
    Models.ClaudeOpus_4_7,
    Models.ClaudeOpus_4_6,
    Models.ClaudeOpus_4_5,
    Models.ClaudeSonnet_4_6,
    Models.ClaudeSonnet_4_5,
    Models.ClaudeHaiku_4_5,
)

GPTModels: Final = (Models.GPT_5_5, Models.GPT_5_4)

AllModels: Final = ClaudeModels + GPTModels
