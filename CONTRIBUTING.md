# Contributing to claudexia-python

Thanks for considering a contribution! This SDK is intentionally a thin
wrapper — most behavior lives in the upstream `anthropic` and `openai`
packages.

## Setup

```bash
git clone https://github.com/claudexia-api/claudexia-python.git
cd claudexia-python
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
python -c "import claudexia; print(claudexia.__version__)"
```

## What we accept

- Bug fixes
- Documentation improvements
- New runnable examples in `examples/`
- New model ID constants when Claudexia adds models
- Type-stub improvements

## What we do not accept (here)

- Changes that diverge from the upstream `anthropic` / `openai` SDK API
  surfaces — those should be issues on the upstream repos
- Breaking renames of public exports without a deprecation cycle

## Pull request flow

1. Fork
2. Branch off `main`: `git checkout -b fix/short-description`
3. Make changes, add an example if relevant
4. Open a PR with a clear description and link to any related issue

## Reporting bugs

Use [GitHub Issues](https://github.com/claudexia-api/claudexia-python/issues).
Include: SDK version, Python version, OS, minimal repro, expected vs
actual behavior.

For account / billing / API issues unrelated to the SDK, contact
support@claudexia.tech.
