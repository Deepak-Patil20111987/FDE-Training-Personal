"""Legacy Settlement Core integration: batch file out, response file in (increment 3.4).

Settlement Core has no API. Approved instructions are written to a flat file before
the 18:00 cut-off; the core returns a response file later.
TODO(3.4): swap local folders for the S3 drop/response prefixes.
"""

import csv
from datetime import date
from pathlib import Path

FIELDS = ["break_id", "trade_id", "action", "approved_by"]


def write_batch(rows: list[dict], out_dir: Path, run_date: date | None = None) -> Path:
    """Only call with human-approved rows - nothing writes into the core without approval."""
    missing = [r for r in rows if not r.get("approved_by")]
    if missing:
        raise ValueError(f"{len(missing)} row(s) lack an approver; refusing to write batch")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"sdc_batch_{(run_date or date.today()).isoformat()}.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows({k: r[k] for k in FIELDS} for r in rows)
    return path


def read_response(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
