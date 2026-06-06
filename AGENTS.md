# AGENTS.md

## Project overview

This repository is a **Cosmetic Shopping Assistant** AIML 2.0 chatbot knowledge base. It contains no application server code—only AIML patterns, substitution files, and bot properties.

| Path | Purpose |
|------|---------|
| `files/cosmeticshopping.aiml` | Main conversation patterns and responses |
| `system/cosmeticassistant.properties` | Bot configuration (defaults, sentence splitters) |
| `substitutions/` | Text normalization rules (normal, denormal, person, etc.) |

## Local development

### Prerequisites

- Python 3.12+
- `pip`

### Install dependencies

```bash
pip install -r requirements.txt
```

Uses [pyaiml2](https://github.com/helix90/pyaiml2) as the AIML 2.0 interpreter (`pyaiml21` is incompatible with Python 3.12).

### Run the chatbot (interactive)

```bash
python scripts/run_chat.py
```

Type messages at the prompt; enter `quit` to exit.

### Run smoke tests

```bash
python scripts/test_bot.py
```

### Validate AIML XML

```bash
xmllint --noout files/cosmeticshopping.aiml
```

## Cursor Cloud specific instructions

- **No long-running services** are required. The bot is a single-process CLI application loaded by `scripts/run_chat.py`.
- **Dependency refresh** on VM startup: `pip install -r requirements.txt` (see update script).
- **Substitutions**: `pyaiml2` looks for substitution files under a hardcoded `pandora/` path inside its package. `scripts/run_chat.py` loads substitutions from `substitutions/` explicitly—always use that script rather than calling `AIMLInterpreter` directly.
- **Known interpreter limits**: Some advanced AIML 2.0 patterns (e.g. `DOES * CONTAIN *` with `<think>`) may fall through to fallback responses in pyaiml2. Greeting, product, skin-type, order-status, and goodbye flows work reliably.
- **No lint config** exists in this repo. Use `xmllint` for XML validation and `scripts/test_bot.py` for functional smoke tests.
