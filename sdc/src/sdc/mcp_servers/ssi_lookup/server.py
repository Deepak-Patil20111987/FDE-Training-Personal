"""Read-only SSI lookup tool. TODO(2.7): expose as an MCP server (see trade_lookup)."""

from sdc import data
from sdc.guardrails.redact import redact


def get_ssi(counterparty_id: str) -> dict | None:
    """Return standing settlement instructions for a counterparty (account masked)."""
    ssi = data.ssis().get(counterparty_id)
    if ssi is None:
        return None
    record = ssi.model_dump()
    record["account_number"] = redact(record["account_number"])
    return record
