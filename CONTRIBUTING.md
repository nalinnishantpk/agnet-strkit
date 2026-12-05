# Contributing

Thank you for helping improve the Agentic AI Starter Kit.

## Ways to contribute

- Report a reproducible bug or unclear documentation.
- Propose a focused feature through an issue.
- Add tests for edge cases or security boundaries.
- Improve examples while keeping them runnable without paid API keys.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Pull requests

- Keep changes focused and explain the use case.
- Add or update tests for behavior changes.
- Update documentation when public behavior changes.
- Do not add secrets, credentials, personal data, or unapproved third-party code.
- Clearly identify any new network, filesystem, or process-execution behavior.

By submitting a contribution, you agree that it may be distributed under the repository's Apache-2.0 license.
