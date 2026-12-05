# Agentic AI Starter Kit

A practical, open-source learning and engineering project for building small, observable, and safer agentic AI workflows in Python.

> **Project status:** Early-stage starter kit. Interfaces and examples are intentionally small so contributors can understand, test, and extend them.

## Why this project exists

Agentic AI applications combine language models, tools, state, and decision loops. That combination is powerful, but it also introduces operational risks: opaque tool calls, uncontrolled execution, unexpected costs, and weak evaluation.

This repository explores approachable engineering patterns for those challenges through runnable examples, explicit tool boundaries, tests, and documentation.

## Initial capabilities

- **Tool contracts:** declare tools with names, descriptions, input schemas, and callable implementations.
- **Controlled execution:** validate inputs and enforce a per-run tool-call limit.
- **Auditable traces:** record each tool invocation and its outcome.
- **Provider-neutral design:** keep orchestration separate from any specific model provider.
- **Responsible-by-design defaults:** no arbitrary shell execution, no implicit network access, and no hidden tool permissions.

The first release focuses on a deterministic local tool runner. Model-provider integrations and MCP connectivity are planned extensions, not current capabilities.

## Quickstart

Requires Python 3.10 or newer.

```bash
git clone https://github.com/nalinnishantpk/agnet-strkit.git
cd agnet-strkit
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
pytest
python examples/basic_tool_workflow.py
```

## Example

```python
from agentic_starter import Tool, ToolRunner

def add(a: int, b: int) -> dict[str, int]:
    return {"sum": a + b}

runner = ToolRunner(max_calls=3)
runner.register(
    Tool(
        name="add",
        description="Add two integers",
        input_schema={
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"},
            },
            "required": ["a", "b"],
            "additionalProperties": False,
        },
        handler=add,
    )
)

result = runner.invoke("add", {"a": 2, "b": 3})
print(result.output)  # {'sum': 5}
print(result.trace)
```

## Repository layout

```
src/agentic_starter/   Tool contracts, validation, runner, and trace models
tests/                Automated tests
examples/             Runnable local examples
docs/                 Architecture and security notes
```

## Roadmap

- [x] Deterministic local tool runner
- [x] JSON-schema input validation
- [x] Invocation limits and structured traces
- [ ] Optional LLM planning adapter
- [ ] MCP client integration
- [ ] Evaluation harness for task success and tool-use quality
- [ ] Optional budget and latency policies
- [ ] More examples and community feedback

Roadmap items are intentions, not claims of existing functionality.

## Contributing

Contributions are welcome. Start with an issue describing the use case or proposed change. Please include tests for behavior changes and avoid adding tools that execute arbitrary commands or access external systems without explicit configuration.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

Apache-2.0. See [LICENSE](LICENSE).

## Project reach and impact

This is a new project, so it does not yet claim downloads, dependent organizations, or an established contributor community. Early impact will be assessed through reproducible examples, issue discussions, external contributions, adoption, and improvements driven by user feedback.
