# Security and safe use

This project is an educational starter kit, not a hardened production agent framework.

## Current safeguards

- Explicit tool registration; no dynamic tool loading.
- JSON Schema validation before execution.
- A configurable invocation-count limit.
- Structured records for successful and failed handler calls.
- No built-in arbitrary shell, browser, or network tool.

## Important limitations

The runner is not a sandbox. Python handlers execute with the permissions of the Python process. A malicious or unsafe handler can access files, networks, credentials, or other resources available to that process.

The call limit is not a monetary budget, timeout, concurrency limit, or rate limiter. The trace may contain sensitive argument values if callers pass them; do not log secrets or personal data.

## Recommendations

- Review every handler before registering it.
- Use least-privilege credentials and isolated execution environments.
- Add application-specific authorization checks for sensitive actions.
- Avoid passing secrets or personal data into traces.
- Add timeouts, resource controls, and redaction before production use.
- Treat model-generated tool arguments as untrusted input.

Please report suspected vulnerabilities privately to the repository maintainer rather than publishing exploit details in an issue.
