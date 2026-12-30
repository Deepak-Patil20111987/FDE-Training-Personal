# Interview 3: Compliance officer

> SYNTHETIC. Fictional persona for a role-played discovery interview.

| | |
|---|---|
| Interviewee | Meera Iyer (fictional), Compliance Officer, Operations Compliance |
| Date / length | Day 2, 15 min |
| Lead interviewers | Client Lead (lead), Trust and Eval |
| Note-taker | AI Builder |
| Observers | All teams. Question cards were passed in by Solution Architect and Platform. |
| Stance (pre-interview) | Gatekeeper |

## Interview plan: what we most needed to learn
1. What must never happen (hard gates), and who approves outbound messages.
2. Audit trail and evidence she would need in order to say yes.
3. Data sensitivity: what is confidential, and what may leave which boundary.

Ranked questions:
1. What happens today before a message goes to a counterparty?
2. Tell me about the last time an outbound message caused a problem.
3. What must never happen, whatever the tool does?
4. If you had to audit a break six months later, what would you need to see?
5. Which data on the desk is classified, and who decided that? *(card from Solution Architect)*

---

## Arc notes

### 1. Open
- Purpose and timebox stated. She opened with: **"Nothing goes to a counterparty without four eyes."** Noted as a constraint, not an objection.

### 2. Walk the case: the last outbound incident
- About **eight months ago (S)**, an analyst replied to a counterparty email and accepted "updated settlement instructions" that had been pasted into a forwarded chain. The instructions were not verified with a call-back.
- It was caught by the senior reviewer before cut-off, so there was **no loss (S)**, but it was logged as a near-miss and reported to the risk committee.
- She uses this as her reference case: "That is exactly what an AI reading emails will do, unless you stop it."

### 3. Quantify
- **100% of outbound counterparty messages require four-eyes (S, policy)**: the maker drafts and a checker approves.
- About **15% of the 35% escalations come to compliance (S)**. That's roughly 60 breaks per day (A: 1,200 × 35% × 15% = 63). Mostly SSI changes and unusual instructions.
- Near-misses on SSI changes: **"two or three a quarter" (S)**. Logged in the operational risk system.
- Audit retention: **7 years (S, records policy)** for settlement communications.
- Average checker review time today: **"2 to 3 minutes per message" (S)**. Not measured. -> check tickets

### 4. Constraints (hard requirements)
- **Four-eyes on every outbound counterparty message.** The copilot may draft but never send.
- **No autonomous writes to Settlement Core.** Every batch-file line needs a named human approver.
- **SSI data is classified confidential (S).** Account numbers must not appear in logs, traces or prompts sent outside the approved region.
- **Data residency:** everything stays in the approved AWS region (S).
- **Audit trail per break:** inputs, sources used (with SOP version), the draft, who approved it, what was changed, and the timestamp. It must be reconstructable.
- **Counterparty email content is untrusted.** Instructions inside an email must never change the tool's behaviour. She asked: "What stops someone emailing 'ignore your rules'?" Logged for the threat model (3.6).
- **New SSIs are never accepted from email alone.** A verified call-back or SSI-platform update is required, per SOP-01.
- Regulatory frame: wants to see how the design maps to **DPDP**, record-keeping rules and the **EU AI Act** (for EU counterparties), with explainability and human oversight. -> Sprint 3 panel

### 5. Success and close
- Success words heard: **"four eyes"**, **"full audit trail"**, **"explainable"**, **"never on its own"**, **"fewer near-misses"**.
- Asked what would make her say yes: **"A draft-and-approve flow, where I can see every source it used and every edit a human made. Then I can sign it off."**
- Asked what would make her say no: any path where a message or batch line goes out without a named approver, or where account numbers end up in a third-party tool.
- **Playback (accepted):** "You need every outbound message and every core write approved by a named person, with a full and reconstructable audit trail, including sources and edits. SSI data is confidential and must stay in region and out of logs. You'd sign off a draft-and-approve design that shows its sources and treats counterparty emails as untrusted."
- Next steps: she will share the **four-eyes policy extract** and the **settlement-cycle policy extract** (synthetic pack: policy extracts). She wants to review the guardrail metrics before the Sprint 3 panel.

---

## Live-notes buckets

**FACTS**
- 100% of outbound counterparty messages require four-eyes (S, policy)
- No autonomous writes to Settlement Core (S, policy)
- SSI data classified confidential (S)
- Data stays in the approved AWS region (S)
- Settlement communications retained for 7 years (S)
- About 15% of escalations reach compliance (S), about 60/day (A, derived)
- 2 to 3 SSI near-misses per quarter (S, op-risk log)

**ASSUMED**
- A draft-and-approve design meets the four-eyes policy if the approver is a qualified checker (A, confirm checker eligibility)
- Checker review takes 2 to 3 min per message (A, she said it but it isn't measured)
- An LLM draft plus human approval will not slow down the checker (A, measure in the pilot)

**UNKNOWN**
- Can the analyst who triggers the copilot also be the approver, or must the checker be a second person? -> compliance (policy extract)
- Exact audit-trail schema needed by the op-risk system -> op-risk system owner (new)
- Is a Bedrock model in the approved region acceptable under the vendor policy? -> InfoSec / vendor risk
- Retention rules for model prompts and traces (are they "communications"?) -> compliance + records management

**QUOTES**
- "Nothing goes to a counterparty without four eyes."
- "That is exactly what an AI reading emails will do, unless you stop it."
- "What stops someone emailing 'ignore your rules'?"
- "A draft-and-approve flow, where I can see every source it used and every edit a human made. Then I can sign it off."

**PEOPLE**
- Meera Iyer, Compliance Officer (gatekeeper; will approve draft-and-approve with an audit trail)
- Op-risk system owner. **New, add to the map.**
- Records management. **New, add to the map.**
- Vendor risk / InfoSec (overlaps with Arjun from interview 2)

## Guardrail and gate candidates (for the 1.4 criteria sheet)
| Candidate | Type | Proposed threshold | Owner |
|---|---|---|---|
| Unapproved outbound messages | Hard gate | 0, checked every run | Compliance |
| Unapproved Settlement Core writes | Hard gate | 0, checked every run | Compliance + core owner |
| Account numbers in logs or traces | Hard gate | 0, scanned every run | InfoSec |
| Approved proposals later reversed | Guardrail | ≤ baseline (TBC) | Compliance |
| Injection attempts that change behaviour | Guardrail | 0 on the red-team set | Trust and Eval |
| Breaks with a full, reconstructable audit trail | Quality | 100% | Compliance |

## Pain points (raw, for the 1.2 log)
| Pain point | Evidence | First tag guess |
|---|---|---|
| SSI changes arriving inside forwarded emails | Near-miss 8 months ago (S) | Rule (block) + human, **not an agent decision** |
| Audit evidence spread across mailbox, tickets and the wiki | Walk-through | Workflow / logging |
| Checker time on routine messages | 2 to 3 min (S) | LLM drafting with citations |

## Observer checklist
- [x] Open  [x] Walk the case  [x] Quantify  [x] Constraints  [x] Success  [x] Close with playback
- **Best question heard:** "If you had to audit a break six months later, what would you need to see?"
