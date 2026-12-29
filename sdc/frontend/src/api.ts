import type { AgentRun, Break, Decision } from "./types";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const resp = await fetch(`/api${path}`, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!resp.ok) {
    throw new Error(`${init?.method ?? "GET"} ${path} failed: ${resp.status}`);
  }
  return (await resp.json()) as T;
}

export const api = {
  listBreaks: () => request<Break[]>("/breaks"),
  runAgent: (breakId: string) => request<AgentRun>(`/breaks/${breakId}/run`, { method: "POST" }),
  submitDecision: (
    breakId: string,
    decision: Decision,
    reviewer: string,
    editedMessage?: string,
  ) =>
    request<AgentRun>(`/breaks/${breakId}/approval`, {
      method: "POST",
      body: JSON.stringify({ decision, reviewer, edited_message: editedMessage ?? null }),
    }),
};
