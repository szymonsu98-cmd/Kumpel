# Kumpel

A safe MVP for a continuously learning companion agent.

## Safety model

- Memory is local and append-only.
- Every action is written to an audit log.
- The agent can propose improvements, but cannot apply code or configuration changes automatically.
- No credentials, network access, or external identity tools are included.

## Run

```bash
python -m pip install -e .
kumpel status
kumpel remember "Prefer concise answers"
kumpel propose "Summarize errors before retrying"
pytest
```
