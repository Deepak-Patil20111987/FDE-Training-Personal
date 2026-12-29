"""Read-only trade lookup tool.

Increment 2.2: starts as a local function.
TODO(2.7): expose as an MCP server, e.g. with `uv add mcp`:

    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("trade-lookup")
    mcp.tool()(get_trade)
    if __name__ == "__main__":
        mcp.run()
"""

from sdc import data


def get_trade(trade_id: str) -> dict | None:
    """Return the booked trade record for ``trade_id``, or None if unknown."""
    trade = data.trades().get(trade_id)
    return trade.model_dump() if trade else None
