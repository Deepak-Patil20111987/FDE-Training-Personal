"""Baseline keyword retriever with citations.

TODO(2.3/2.4): replace with Bedrock Knowledge Base `retrieve` and compare vs LangChain RAG.
"""

import re
from pathlib import Path

from sdc.config import get_settings
from sdc.models import Citation
from sdc.rag.ingest import Chunk, load_sop_chunks

_WORD = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> set[str]:
    return set(_WORD.findall(text.lower()))


class KeywordRetriever:
    def __init__(self, sop_dir: Path | None = None) -> None:
        self.chunks: list[Chunk] = load_sop_chunks(sop_dir or get_settings().data_dir / "sops")

    def retrieve(self, query: str, k: int = 3) -> list[Citation]:
        q = _tokens(query)
        scored = [(len(q & _tokens(c.text + " " + c.section)), c) for c in self.chunks]
        scored = [s for s in scored if s[0] > 0]
        scored.sort(key=lambda s: s[0], reverse=True)
        return [
            Citation(document=c.document, section=c.section, snippet=c.text[:200])
            for _, c in scored[:k]
        ]
