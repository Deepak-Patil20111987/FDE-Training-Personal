"""Local redaction helpers. Bedrock Guardrails config arrives in increment 3.7."""

import re

# Account-number-like tokens: 8+ digits, optionally grouped by spaces/dashes.
_ACCOUNT_RE = re.compile(r"\b\d(?:[\s-]?\d){7,}\b")
# IBAN-like: 2 letters, 2 digits, 10-30 alphanumerics.
_IBAN_RE = re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{10,30}\b")


def redact(text: str) -> str:
    """Mask account numbers so they never reach logs or traces."""
    text = _IBAN_RE.sub("[REDACTED_IBAN]", text)
    return _ACCOUNT_RE.sub("[REDACTED_ACCOUNT]", text)
