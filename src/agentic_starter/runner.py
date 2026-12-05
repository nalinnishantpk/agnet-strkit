"""A deterministic, provider-neutral tool invocation runtime."""

from __future__ import annotations

from typing import Any

from jsonschema import ValidationError
from jsonschema.validators import validator_for

from .models import InvocationResult, Tool, ToolCallRecord


class ToolRunner:
    """Register and invoke explicitly-approved Python tools.

    The runner validates arguments against each tool's JSON Schema before
    execution and enforces a simple invocation budget. It deliberately does
    not discover tools, call a model, access the network, or execute shell
    commands.
    """

    def __init__(self, *, max_calls: int = 10) -> None:
        if not isinstance(max_calls, int) or isinstance(max_calls, bool) or max_calls < 1:
            raise ValueError("max_calls must be a positive integer")
        self.max_calls = max_calls
        self._tools: dict[str, Tool] = {}
        self._calls_used = 0

    @property
    def calls_used(self) -> int:
        """Number of tool invocations attempted in this runner's lifetime."""
        return self._calls_used

    def register(self, tool: Tool) -> None:
        """Register a tool after validating its metadata and schema."""
        if not tool.name or not tool.name.replace("_", "").replace("-", "").isalnum():
            raise ValueError("tool name must contain only letters, numbers, '_' or '-'")
        if tool.name in self._tools:
            raise ValueError(f"tool already registered: {tool.name}")
        if not tool.description.strip():
            raise ValueError("tool description must not be empty")
        if not callable(tool.handler):
            raise TypeError("tool handler must be callable")

        validator_cls = validator_for(tool.input_schema)
        validator_cls.check_schema(tool.input_schema)
        self._tools[tool.name] = tool

    def list_tools(self) -> list[dict[str, Any]]:
        """Return model-friendly tool descriptions without exposing handlers."""
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.input_schema,
            }
            for tool in self._tools.values()
        ]

    def invoke(self, name: str, arguments: dict[str, Any]) -> InvocationResult:
        """Validate and invoke one registered tool, capturing an audit record."""
        if name not in self._tools:
            return InvocationResult(tool_name=name, error=f"unknown tool: {name}")

        if self._calls_used >= self.max_calls:
            return InvocationResult(
                tool_name=name,
                error=f"tool-call limit reached ({self.max_calls})",
            )

        tool = self._tools[name]
        if not isinstance(arguments, dict):
            return InvocationResult(tool_name=name, error="arguments must be a JSON object")

        validator_cls = validator_for(tool.input_schema)
        validator = validator_cls(tool.input_schema)
        try:
            validator.validate(arguments)
        except ValidationError as exc:
            message = exc.message
            return InvocationResult(tool_name=name, error=f"invalid arguments: {message}")

        self._calls_used += 1
        try:
            output = tool.handler(**arguments)
            record = ToolCallRecord(
                tool_name=name,
                arguments=dict(arguments),
                status="success",
                output_summary=repr(output)[:500],
            )
            return InvocationResult(tool_name=name, output=output, trace=[record])
        except Exception as exc:  # noqa: BLE001 - tool failures must be returned in the invocation result
            record = ToolCallRecord(
                tool_name=name,
                arguments=dict(arguments),
                status="error",
                output_summary=f"{type(exc).__name__}: {exc}"[:500],
            )
            return InvocationResult(
                tool_name=name,
                error=f"tool execution failed: {type(exc).__name__}: {exc}",
                trace=[record],
            )
