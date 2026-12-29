import { useEffect, useState } from "react";
import { api } from "./api";
import { ApprovalPanel } from "./components/ApprovalPanel";
import { BreakList } from "./components/BreakList";
import type { AgentRun, Break, Decision } from "./types";

// TODO(3.5): replace with the signed-in analyst from the identity provider.
const REVIEWER = "analyst-1";

export default function App() {
  const [breaks, setBreaks] = useState<Break[]>([]);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [run, setRun] = useState<AgentRun | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api.listBreaks().then(setBreaks).catch((e: Error) => setError(e.message));
  }, []);

  const guard = async (fn: () => Promise<void>) => {
    setBusy(true);
    setError(null);
    try {
      await fn();
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  };

  const select = (id: string) => {
    setSelectedId(id);
    setRun(null);
  };

  const runAgent = () => guard(async () => setRun(await api.runAgent(selectedId!)));

  const decide = (decision: Decision, edited?: string) =>
    guard(async () => setRun(await api.submitDecision(selectedId!, decision, REVIEWER, edited)));

  return (
    <main>
      <h1>Settlement Desk Copilot</h1>
      {error && <p role="alert">{error}</p>}
      <div className="layout">
        <BreakList breaks={breaks} selectedId={selectedId} onSelect={select} />
        <div>
          {selectedId && !run && (
            <button type="button" onClick={runAgent} disabled={busy}>
              Triage {selectedId}
            </button>
          )}
          {run && <ApprovalPanel key={`${run.brk.break_id}-${run.status}`} run={run} onDecision={decide} />}
        </div>
      </div>
    </main>
  );
}
