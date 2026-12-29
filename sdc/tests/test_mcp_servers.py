from sdc.mcp_servers.ssi_lookup.server import get_ssi
from sdc.mcp_servers.trade_lookup.server import get_trade


def test_get_trade_known_and_unknown():
    assert get_trade("T-1001")["counterparty_id"] == "CP-ALPHA"
    assert get_trade("T-404") is None


def test_get_ssi_masks_account():
    ssi = get_ssi("CP-ALPHA")
    assert ssi is not None
    assert "12345678901" not in ssi["account_number"]
