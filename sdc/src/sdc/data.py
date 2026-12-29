"""Loads the synthetic data pack. Replace with real mock services in Sprint 2/3."""

import json
from functools import lru_cache
from pathlib import Path

from sdc.config import get_settings
from sdc.models import SSI, Break, Trade


def _load(name: str, data_dir: Path | None = None) -> list[dict]:
    path = (data_dir or get_settings().data_dir) / name
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache
def trades() -> dict[str, Trade]:
    return {t["trade_id"]: Trade(**t) for t in _load("trades.json")}


@lru_cache
def ssis() -> dict[str, SSI]:
    return {s["counterparty_id"]: SSI(**s) for s in _load("ssi.json")}


@lru_cache
def breaks() -> dict[str, Break]:
    return {b["break_id"]: Break(**b) for b in _load("sample_breaks.json")}
