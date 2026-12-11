# Podes — Personal AI Telegram Assistant

<p align="center"><strong>A Telegram-based AI assistant for exploring Piyush Shukla's professional profile, technical experience, projects, and development work.</strong></p>

<p align="center">
  <a href="https://t.me/panditofcodes_bot">Open Podes on Telegram</a> ·
  <a href="https://github.com/panditofcodes">GitHub Profile</a> ·
  <a href="https://t.me/panditofcodes">Connect on Telegram</a>
</p>

---

## Overview

**Podes** is a personal AI assistant built for Telegram. It combines a conversational interface with a curated Markdown knowledge base so people can ask questions about Piyush Shukla's professional journey, ERPNext and Frappe experience, technical skills, and selected development projects.

## Features

- Telegram commands, inline menus, and conversational chat.
- AI-powered responses using GroqCloud.
- Markdown knowledge retrieval.
- Recent conversation context for follow-up questions.
- Professional profile, experience, projects, technical skills, and contact sections.
- Direct contact shortcuts for WhatsApp, email, and Telegram.
- Environment-based configuration for runtime secrets.

> Podes is an informational portfolio assistant. AI-generated responses can be incomplete or inaccurate; verify important technical or business information independently.

## Technology

| Component | Technology |
|---|---|
| Language | Python |
| Telegram integration | `python-telegram-bot` |
| AI provider | GroqCloud |
| Knowledge format | Markdown |
| Runtime | Python 3.12 |
| Dependencies | See `requirements.txt` |

## Project structure

```text
podes/
├── app/
│   ├── config/          # Application configuration
│   ├── handlers/        # Telegram command and callback handlers
│   ├── keyboards/       # Telegram inline keyboards
│   ├── services/        # AI, Groq, and knowledge services
│   ├── utils/           # Shared utilities
│   └── main.py          # Application entry point
├── knowledge/
│   ├── experience/      # Professional experience knowledge
│   ├── profile/         # About, journey, and contact information
│   ├── projects/        # Selected project descriptions
│   ├── technical/       # Architecture, tools, and skills
│   └── AI_RULES.md      # Assistant behavior and response rules
├── .env.example
├── requirements.txt
└── test_knowledge.py
```

## Run locally

### Requirements

- Python 3.12
- Telegram bot token from [@BotFather](https://t.me/BotFather)
- GroqCloud API key
- Git

### 1. Clone

```bash
git clone git@github.com:panditofcodes/podes.git
cd podes
```

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment

```bash
cp .env.example .env
```

Edit `.env` and provide all values required by the application. Use `.env.example` as the authoritative list of configuration variable names. Never commit `.env` or publish API keys, bot tokens, private keys, or credentials.

### 5. Start Podes

```bash
python -m app.main run
```

Open the configured bot in Telegram and send `/start`.

## Knowledge base

The Markdown knowledge base is grouped by subject:

- `knowledge/profile/` — public profile and contact information.
- `knowledge/experience/` — professional experience and business-process domains.
- `knowledge/projects/` — selected development and integration work.
- `knowledge/technical/` — skills, tools, infrastructure, and architecture.
- `knowledge/AI_RULES.md` — response guidance, factuality, and confidentiality rules.

Keep this content factual, current, and suitable for public disclosure. Do not add confidential client material, private business records, credentials, internal URLs, or personal data belonging to other people.

## Development checks

```bash
python -m compileall -q app test_knowledge.py
python test_knowledge.py
```

The GitHub Actions workflow included with this pack performs a Python compilation check. Compilation is not a substitute for end-to-end testing against Telegram and the configured AI provider.

## Security and privacy

- Keep `.env` local; it should remain excluded by `.gitignore`.
- Keep `.env.example` limited to variable names and safe placeholders.
- Rotate credentials immediately if they are exposed.
- Do not put confidential client, employer, employee, customer, or supplier information in the knowledge base.
- See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## Roadmap

Potential future improvements (not claims of existing functionality):

- Expand automated unit and integration test coverage.
- Improve observability and structured error handling.
- Add deployment documentation and operational runbooks.
- Refine knowledge retrieval and response evaluation.
- Publish versioned releases.

## Project links

- Telegram bot: https://t.me/panditofcodes_bot
- GitHub: https://github.com/panditofcodes
- Telegram: https://t.me/panditofcodes

## License

The application source code is distributed under the MIT License. The professional knowledge base and personal profile content are not included in that software license and remain all rights reserved unless separate written permission is granted. See [LICENSE](LICENSE) and [KNOWLEDGE_LICENSE.md](KNOWLEDGE_LICENSE.md).

<p align="center">Built by <a href="https://github.com/panditofcodes">PANDITOF CODES</a></p>
