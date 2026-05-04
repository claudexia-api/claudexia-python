"""Minimal Claudexia OpenAI-compatible chat call."""

from claudexia.openai_compat import OpenAI

client = OpenAI()

resp = client.chat.completions.create(
    model="claude-sonnet-4.6",
    messages=[{"role": "user", "content": "Hello, Claude. Say hi back."}],
)

print(resp.choices[0].message.content)
