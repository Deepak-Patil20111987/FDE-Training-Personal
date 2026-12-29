import type { AgentRun, Break } from "../types";

export const BREAKS: Break[] = [
  { break_id: "B-001", trade_id: "T-1001", description: "SSI mismatch", counterparty_email: null },
  { break_id: "B-002", trade_id: "T-1002", description: "Allocation missing", counterparty_email: null },
];

export const RUN: AgentRun = {
  brk: BREAKS[0],
  status: "awaiting_approval",
  triage: {
    break_type: "ssi_mismatch",
    severity: "medium",
    missing_fields: [],
    next_step: "verify SSI",
    confidence: 0.6,
  },
  citations: [{ document: "SOP-01-ssi-mismatch", section: "Steps", snippet: "..." }],
  proposed_message: "Dear counterparty, please confirm.",
  final_message: null,
  approved_by: null,
  steps: 6,
  trace: ["intake", "classify", "extract", "retrieve_sop", "lookup", "propose"],
  error: null,
};

export function jsonResponse(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}
