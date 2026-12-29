"""Splits SOP markdown into sections. TODO(2.3): upload to S3 + Bedrock Knowledge Base."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Chunk:
    document: str
    section: str
    text: str


def load_sop_chunks(sop_dir: Path) -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(sop_dir.glob("*.md")):
        section, lines = "Overview", []
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                if lines:
                    chunks.append(Chunk(path.stem, section, "\n".join(lines).strip()))
                section, lines = line[3:].strip(), []
            elif not line.startswith("# "):
                lines.append(line)
        if lines:
            chunks.append(Chunk(path.stem, section, "\n".join(lines).strip()))
    return [c for c in chunks if c.text]
