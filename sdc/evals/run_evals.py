"""Offline eval runner. Usage: uv run python evals/run_evals.py [--min-accuracy 0.8]

TODO(4.2): add RAG faithfulness/context precision, trajectory eval, LLM-as-judge.
TODO(4.6): call from CI and fail the PR below the threshold.
"""

import argparse
import json
import sys
from pathlib import Path

from sdc.agent import graph
from sdc.data import breaks
from sdc.llm.client import get_llm_client
from sdc.rag.retriever import KeywordRetriever

GOLDEN = Path(__file__).with_name("golden_set.jsonl")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-accuracy", type=float, default=0.0)
    args = parser.parse_args()

    cases = [json.loads(line) for line in GOLDEN.read_text().splitlines() if line.strip()]
    llm, retriever = get_llm_client(), KeywordRetriever()
    type_ok = sop_ok = 0
    for case in cases:
        state = graph.start(breaks()[case["break_id"]], llm, retriever)
        got_type = state.triage.break_type.value if state.triage else None
        got_sop = state.citations[0].document if state.citations else None
        type_ok += got_type == case["expected_break_type"]
        sop_ok += got_sop == case["expected_sop"]
        print(f"{case['id']}: type={got_type} sop={got_sop} status={state.status.value}")

    n = len(cases)
    accuracy = type_ok / n
    print(f"\nbreak_type accuracy: {accuracy:.2f}  sop hit rate: {sop_ok / n:.2f}  (n={n})")
    return 0 if accuracy >= args.min_accuracy else 1


if __name__ == "__main__":
    sys.exit(main())
