"""Small data models used by the local tool runner."""

from __future__ import annotations

from dataclasses import dataclass, field
from collections.abc import Callable
from typing import Any

JsonObject = dict[str, Any]
ToolHandler = Callable[..., Any]


@dataclass(frozen=True)
class Tool:
    """A named callable with a JSON Schema contract for its arguments."""

    name: str
    description: str
    input_schema: JsonObject
    handler: ToolHandler


@dataclass(frozen=True)
class ToolCallRecord:
    """Auditable record of one attempted tool invocation."""

    tool_name: str
    arguments: JsonObject
    status: str
    output_summary: str


@dataclass
class InvocationResult:
    """Result returned by ToolRunner.invoke."""

    tool_name: str
    output: Any = None
    error: str | None = None
    trace: list[ToolCallRecord] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """Whether the invocation completed successfully."""
        return self.error is None
