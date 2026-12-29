import { useState } from "react";
import type { AgentRun, Decision } from "../types";

interface Props {
  run: AgentRun;
  onDecision: (decision: Decision, editedMessage?: string) => void;
}

/** Human approval step: nothing goes to a counterparty without four-eyes. */
export function ApprovalPanel({ run, onDecision }: Props) {
  const [draft, setDraft] = useState(run.proposed_message ?? "");
  const awaiting = run.status === "awaiting_approval";
  const edited = draft !== (run.proposed_message ?? "");

  return (
    <section aria-label="Approval">
      <p>
        Status: <strong data-testid="run-status">{run.status}</strong>
        {run.triage && (
          <>
            {" "}· {run.triage.break_type} ({run.triage.severity}, confidence{" "}
            {run.triage.confidence.toFixed(2)})
          </>
        )}
      </p>
      {run.error && <p role="alert">{run.error}</p>}

      {run.citations.length > 0 && (
        <>
          <h3>Sources</h3>
          <ul>
            {run.citations.map((c) => (
              <li key={`${c.document}-${c.section}`}>
                {c.document} § {c.section}
              </li>
            ))}
          </ul>
        </>
      )}

      <label htmlFor="draft">Draft message</label>
      <textarea
        id="draft"
        rows={5}
        value={awaiting ? draft : (run.final_message ?? run.proposed_message ?? "")}
        onChange={(e) => setDraft(e.target.value)}
        disabled={!awaiting}
      />

      {awaiting && (
        <div className="actions">
          <button type="button" onClick={() => onDecision(edited ? "edit" : "approve", edited ? draft : undefined)}>
            {edited ? "Approve edited" : "Approve"}
          </button>
          <button type="button" onClick={() => onDecision("reject")}>
            Reject
          </button>
        </div>
      )}
    </section>
  );
}
