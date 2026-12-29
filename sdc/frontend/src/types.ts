// Mirrors the pydantic models in src/sdc/models.py and src/sdc/agent/state.py.
export interface Break {
  break_id: string;
  trade_id: string;
  description: string;
  counterparty_email: string | null;
}

export type RunStatus =
  | "running"
  | "awaiting_approval"
  | "escalated"
  | "done"
  | "rejected"
  | "failed";

export interface Citation {
  document: string;
  section: string;
  snippet: string;
}

export interface TriageResult {
  break_type: string;
  severity: "low" | "medium" | "high";
  missing_fields: string[];
  next_step: string;
  confidence: number;
}

export interface AgentRun {
  brk: Break;
  status: RunStatus;
  triage: TriageResult | null;
  citations: Citation[];
  proposed_message: string | null;
  final_message: string | null;
  approved_by: string | null;
  steps: number;
  trace: string[];
  error: string | null;
}

export type Decision = "approve" | "edit" | "reject";
