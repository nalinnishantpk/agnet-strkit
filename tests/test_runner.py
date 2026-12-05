import pytest

from agentic_starter import Tool, ToolRunner


def make_add_tool():
    return Tool(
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
        handler=lambda a, b: {"sum": a + b},
    )


def test_registered_tool_is_listed_without_handler():
    runner = ToolRunner()
    runner.register(make_add_tool())
    listed = runner.list_tools()
    assert listed[0]["name"] == "add"
    assert "handler" not in listed[0]


def test_invoke_valid_tool_and_capture_trace():
    runner = ToolRunner()
    runner.register(make_add_tool())

    result = runner.invoke("add", {"a": 4, "b": 5})

    assert result.ok
    assert result.output == {"sum": 9}
    assert result.trace[0].status == "success"
    assert runner.calls_used == 1


def test_invalid_arguments_do_not_execute_handler():
    runner = ToolRunner()
    runner.register(make_add_tool())

    result = runner.invoke("add", {"a": "4", "b": 5})

    assert not result.ok
    assert "invalid arguments" in result.error
    assert runner.calls_used == 0


def test_unknown_tool_returns_error():
    result = ToolRunner().invoke("missing", {})
    assert not result.ok
    assert "unknown tool" in result.error


def test_duplicate_tool_registration_is_rejected():
    runner = ToolRunner()
    runner.register(make_add_tool())
    with pytest.raises(ValueError, match="already registered"):
        runner.register(make_add_tool())


def test_call_limit_is_enforced():
    runner = ToolRunner(max_calls=1)
    runner.register(make_add_tool())

    assert runner.invoke("add", {"a": 1, "b": 2}).ok
    blocked = runner.invoke("add", {"a": 2, "b": 3})

    assert not blocked.ok
    assert "limit reached" in blocked.error
    assert runner.calls_used == 1


def test_handler_exception_is_captured():
    runner = ToolRunner()
    runner.register(
        Tool(
            name="explode",
            description="Raise an exception for testing",
            input_schema={"type": "object", "properties": {}, "additionalProperties": False},
            handler=lambda: 1 / 0,
        )
    )

    result = runner.invoke("explode", {})

    assert not result.ok
    assert "ZeroDivisionError" in result.error
    assert result.trace[0].status == "error"


def test_invalid_call_limit_is_rejected():
    with pytest.raises(ValueError):
        ToolRunner(max_calls=0)
