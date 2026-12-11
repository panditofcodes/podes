# Security Policy

## Supported version

Security reports should target the latest version available on the repository's
default branch.

## Reporting a vulnerability

Do not publish exploitable vulnerability details, credentials, bot tokens,
API keys, or private logs in a public issue.

Report suspected vulnerabilities privately through:
https://github.com/panditofcodes

Include a concise description, affected component, safe reproduction steps,
potential impact, and suggested mitigation if known.

## Credential handling

- Store runtime secrets in `.env` or a secret manager.
- Never commit `.env`, private keys, access tokens, or API credentials.
- Revoke or rotate any credential that is exposed.
- Remove sensitive values from logs and diagnostic output.
