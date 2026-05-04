<div align="center">

<img src="https://claudexia.tech/favicon-192.png" alt="Claudexia" width="80" height="80" />

# claudexia-python

**Claudexia Python SDK** — drop-in for `anthropic` and `openai`,
pointed at [api.claudexia.tech](https://claudexia.tech).

[![PyPI](https://img.shields.io/badge/PyPI-coming%20soon-blue?logo=pypi)](https://pypi.org/project/claudexia/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/claudexia-api/claudexia-python?style=social)](https://github.com/claudexia-api/claudexia-python)
[![Twitter Follow](https://img.shields.io/twitter/follow/claudexiatech?style=social)](https://x.com/claudexiatech)

[Website](https://claudexia.tech) · [Pricing](https://claudexia.tech/#pricing) · [Blog](https://claudexia.tech/blog) · [Node SDK](https://github.com/claudexia-api/claudexia-node)

</div>

---

## Why Claudexia

[Claudexia](https://claudexia.tech) is a Claude API gateway for developers
who hit walls with Anthropic directly:

- 💸 **Pay per token, no monthly subscription** — top up $5, use $5
- 🌍 **Works from anywhere** — no VPN, SBP/card/USDT/BTC payment
- 🔌 **Drop-in** — same Anthropic SDK API, just change one base URL
- 🎯 **All Claude models** — Opus 4.7, Sonnet 4.6, Haiku 4.5, plus GPT-5.5 / 5.4
- 🛠️ **Tool-compatible** — Cursor, Claude Code, Cline, Roo Code, Continue, OpenCode, LangChain, LlamaIndex

## Install

```bash
pip install claudexia
# or
uv add claudexia
# or
poetry add claudexia
```

> **Note**: package is published from this repo and is also installable
> directly from GitHub:
> `pip install git+https://github.com/claudexia-api/claudexia-python`

## Quickstart

```python
from claudexia import Claudexia

client = Claudexia()  # reads CLAUDEXIA_API_KEY from env

resp = client.messages.create(
    model="claude-sonnet-4.6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)

print(resp.content)
```

## Drop-in migration from `anthropic`

If you already use the official Anthropic Python SDK, the diff is two
lines:

```diff
- from anthropic import Anthropic
+ from claudexia import Claudexia

- client = Anthropic()
+ client = Claudexia()
```

Everything else — `messages.create`, `messages.stream`, tool use, vision,
prompt caching — works identically. We extend the official SDK, we don't
reimplement it.

## OpenAI-compatible mode

If your code already talks to the OpenAI Chat Completions API, swap to
Claudexia without touching call sites:

```python
from claudexia.openai_compat import OpenAI

client = OpenAI()  # reads CLAUDEXIA_API_KEY from env

resp = client.chat.completions.create(
    model="claude-sonnet-4.6",  # any Claudexia model works
    messages=[{"role": "user", "content": "Hi"}],
)
```

## Streaming

```python
from claudexia import Claudexia

client = Claudexia()

with client.messages.stream(
    model="claude-sonnet-4.6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Write a haiku."}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
```

## Supported models

| Model ID | Family | Notes |
|---|---|---|
| `claude-opus-4.7` | Opus | Top reasoning, most capable |
| `claude-opus-4.6` | Opus | Previous gen flagship |
| `claude-opus-4.5` | Opus | Stable, cost-balanced |
| `claude-sonnet-4.6` | Sonnet | Best price/perf, default for most agents |
| `claude-sonnet-4.5` | Sonnet | Stable |
| `claude-haiku-4.5` | Haiku | Fastest, cheapest |
| `gpt-5.5` | GPT | Frontier OpenAI |
| `gpt-5.4` | GPT | Stable OpenAI |

Type-safe constants:

```python
from claudexia import Models

resp = client.messages.create(model=Models.ClaudeSonnet_4_6, ...)
```

Live per-million-token pricing: https://claudexia.tech/#pricing

## Claudexia vs alternatives

|                       | **Claudexia** | Anthropic Direct | OpenRouter |
|-----------------------|:-------------:|:----------------:|:----------:|
| Drop-in Anthropic SDK | ✅            | ✅                | ⚠️ partial |
| OpenAI-compatible     | ✅            | ❌                | ✅         |
| Pay-as-you-go         | ✅            | ✅                | ✅         |
| No monthly minimum    | ✅            | ❌                | ✅         |
| SBP / Russian card    | ✅            | ❌                | ❌         |
| USDT / BTC / ETH      | ✅            | ❌                | ✅ (limited)|
| No VPN required       | ✅            | ❌ (some regions) | ✅         |
| No Anthropic account  | ✅            | ❌                | ✅         |

Deeper comparisons:
- [Claudexia vs OpenRouter](https://claudexia.tech/blog/claudexia-vs-openrouter)
- [Claudexia vs LiteLLM](https://claudexia.tech/blog/claudexia-vs-litellm)
- [Claudexia vs Helicone & Portkey](https://claudexia.tech/blog/claudexia-vs-helicone-portkey)

## Tools that work with Claudexia

Anything that supports a custom Anthropic or OpenAI base URL works out
of the box. Battle-tested with:

- [Cursor](https://claudexia.tech/blog/cursor-claude-setup)
- [Claude Code](https://claudexia.tech/blog/claude-code-setup-guide)
- [OpenCode](https://opencode.ai/)
- [Cline](https://cline.bot/)
- [Roo Code](https://roocode.com/)
- [Continue](https://continue.dev/)
- [Aider](https://aider.chat/)
- [LangChain](https://python.langchain.com/) / [LangGraph](https://langchain-ai.github.io/langgraph/)
- [LlamaIndex](https://docs.llamaindex.ai/)

## Examples

Runnable examples in [`examples/`](./examples):

- [`basic.py`](./examples/basic.py) — Anthropic-style chat
- [`openai_compat.py`](./examples/openai_compat.py) — OpenAI-style chat
- [`streaming.py`](./examples/streaming.py) — token streaming via SSE

```bash
CLAUDEXIA_API_KEY=sk-... python examples/basic.py
```

## Resources

- 📖 [Engineering blog](https://claudexia.tech/blog) — 40+ deep guides
- 💸 [Pricing](https://claudexia.tech/#pricing)
- 📥 [Get an API key](https://claudexia.tech/register)
- 🐦 [@claudexiatech](https://x.com/claudexiatech)
- 📧 support@claudexia.tech

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md). Bug reports and PRs welcome.

## License

MIT — see [LICENSE](./LICENSE).
