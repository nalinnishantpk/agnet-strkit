"""Run a tiny deterministic tool workflow without any API keys."""

from agentic_starter import Tool, ToolRunner


def lookup_shipping_status(order_id: str) -> dict[str, str]:
    """Example local fixture; replace with an approved integration."""
    sample = {
        "CNX-1001": "In transit",
        "CNX-1002": "Delivered",
    }
    return {"order_id": order_id, "status": sample.get(order_id, "Unknown")}


def main() -> None:
    runner = ToolRunner(max_calls=2)
    runner.register(
        Tool(
            name="shipping_status",
            description="Look up a sample order status from local fixture data",
            input_schema={
                "type": "object",
                "properties": {"order_id": {"type": "string", "minLength": 1}},
                "required": ["order_id"],
                "additionalProperties": False,
            },
            handler=lookup_shipping_status,
        )
    )

    result = runner.invoke("shipping_status", {"order_id": "CNX-1001"})
    if not result.ok:
        raise SystemExit(result.error)

    print("Tool output:", result.output)
    print("Audit trace:", result.trace)


if __name__ == "__main__":
    main()
