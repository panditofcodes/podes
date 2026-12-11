# Contributing

Thanks for your interest in Podes.

Podes is a personal portfolio assistant. Contributions should preserve factual
accuracy, privacy, and the project's public scope.

## Before opening a change

1. Open an issue describing the bug or proposed improvement.
2. Keep changes focused and explain the reason for the change.
3. Do not include secrets, credentials, private URLs, client data, or personal
   information belonging to other people.
4. Do not copy or modify reserved portfolio knowledge content without
   permission. See `KNOWLEDGE_LICENSE.md`.

## Development setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Fill in the required local environment values before running the bot.

## Checks

```bash
python -m compileall -q app test_knowledge.py
python test_knowledge.py
```

Also test changed Telegram interactions manually with a development bot.

## Pull requests

Include a summary, motivation, testing performed, and relevant documentation
updates. Do not submit material you do not have the right to contribute.
