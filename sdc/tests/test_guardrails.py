from sdc.guardrails.redact import redact


def test_redacts_account_numbers():
    out = redact("settle to account 12345678901 please")
    assert "12345678901" not in out
    assert "[REDACTED_ACCOUNT]" in out


def test_keeps_short_numbers():
    assert redact("price 141.80 qty 250") == "price 141.80 qty 250"
