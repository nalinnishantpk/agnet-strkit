# Architecture

## Current execution path

1. A developer defines a `Tool` with a name, description, JSON Schema, and Python handler.
2. The developer explicitly registers the tool with `ToolRunner`.
3. A caller supplies a tool name and JSON-object arguments.
4. The runner checks that the tool exists, enforces the invocation limit, and validates arguments.
5. The registered handler executes, and the result plus a compact trace is returned.

## Trust boundaries

- Tool registration is explicit; there is no automatic discovery.
- Arguments are schema-validated before the handler is called.
- A per-runner invocation limit bounds the number of successful execution attempts.
- The runner does not itself perform network requests, shell execution, filesystem access, or model calls.
- A tool handler is ordinary Python code and can still have side effects. Only register handlers you trust.

## Planned extension points

Future work may add a model adapter that proposes tool calls, an MCP client adapter, policy hooks, and an evaluation harness. Those features should preserve explicit tool allowlists, schema validation, bounded execution, and auditable outcomes.
