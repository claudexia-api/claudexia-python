"""Minimal Claudexia (Anthropic-style) chat call."""

from claudexia import Claudexia

client = Claudexia()

resp = client.messages.create(
    model="claude-sonnet-4.6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude. Say hi back."}],
)

print(resp.content)
