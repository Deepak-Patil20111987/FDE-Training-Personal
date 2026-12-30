# Interview 2: Ops team lead

> SYNTHETIC. Fictional persona for a role-played discovery interview.

| | |
|---|---|
| Interviewee | Priya Nair (fictional), Settlement Ops team lead (day shift, 22 analysts) |
| Date / length | Day 2, 15 min |
| Lead interviewers | Client Lead (lead), AI Builder |
| Note-taker | Solution Architect |
| Observers | All teams. Question cards were passed in by Platform and Trust and Eval. |
| Stance (pre-interview) | Cautious about adoption |

## Interview plan: what we most needed to learn
1. How a break is actually worked, step by step, and where the time goes.
2. The real share of routine breaks, by break type.
3. What would make analysts trust or reject a copilot.

Ranked questions:
1. Walk me through the last break you handled, step by step.
2. How long did that one take, and how much of it was waiting?
3. Which kinds of break do your analysts close without having to think?
4. Who fixes a bad SSI record, and how often does that happen? *(card from AI Builder)*
5. What worries you most about changing how the desk works?

---

## Arc notes

### 1. Open
- Purpose and timebox stated. She first asked: "Is this about reducing my team?" We answered that it's about the problem, not headcount, and wrote the question down as a concern.

### 2. Walk the case: the last break she handled (SSI mismatch, this morning)
1. Break appears in the **ops dashboard** queue, flagged "SSI mismatch".
2. She opens **trade capture** to check the booked trade (about 2 min).
3. She opens the **SSI database** to check the counterparty's custodian, BIC and account (about 2 min).
4. She searches the **shared mailbox** for any SSI change notice from the counterparty (about 5 min). "This is the slow part. Subject lines are useless."
5. She checks the **ops wiki** SOP. "Juniors read it. Seniors don't, they just know." (about 1 to 3 min)
6. She drafts an email to the counterparty from a personal template in Outlook (about 4 min).
7. She waits for the reply (hours). The ticket stays open, and this waiting time is counted in the 22 min.
8. When the reply arrives, she updates the ticket. If an instruction must change, it goes into the **Settlement Core batch file** before the **18:00 IST cut-off (S)**.
- **Hands-on effort for that break: about 15 min (S)**, spread over about 3 hours elapsed.

### 3. Quantify
- About **55% of breaks are SSI mismatch or missing allocation (S)**. "Both are basically look at the reference record, then email." This roughly matches the deck shares (28% + 20% = 48%). The gap needs checking against tickets.
- Mean 22 min is **"elapsed on the ticket, not hands-on" (S)**. Effort estimate: **12 to 15 min for routine breaks, 40+ min for corporate actions (S)**.
- About **20 to 25 breaks per analyst per shift (S)**.
- About **30% of analyst time is "chasing" counterparties (S)**. Asked to walk through the last chase: three emails and a phone call over two days, for an unmatched confirmation.
- About **1 in 10 analyst drafts are corrected by a senior before sending (S)**. Common reasons: wrong tone, missing trade reference, wrong value date.
- About **4 to 6 bad SSI records found per week (S)**. They're fixed by the **reference data team**, with a 1 to 2 day turnaround. -> reference data team (new stakeholder)
- Corporate actions are only about 9% of breaks but "eat the seniors' afternoons".

### 4. Constraints
- "My analysts know what they are doing." Any tool that second-guesses them without showing its sources will be ignored.
- Counterparty emails are **free-form and often contain forwarded chains from other parties (S)**. Sometimes they include "please settle to this new account", which by SOP must never be acted on from email alone.
- Some SOPs are out of date or contradict each other. SOP-01 (SSI) and the custodian runbook disagree on call-back verification.
- "Infosec will never agree to an AI reading the mailbox." **Follow-up:** we asked who in infosec, and what they would need to see. Her answer: "Ask for Arjun in InfoSec. He'll want to know where the data goes." She will introduce us.
- **Settlement Core:** flat file at 18:00 IST, response file by **about 20:00 (S)**. "Nobody gets an API. Don't ask."

### 5. Success and close
- Success words heard: **"analysts stay in control"**, **"cuts the mailbox digging"**, **"drafts I don't have to rewrite"**, **"shows where it got the answer"**, **"juniors ramp faster"**.
- What would make her team reject it: "If it's wrong once on an account number, nobody touches it again."
- **Playback (accepted, with one correction):** "Most of your analysts' time goes on gathering, meaning trade, SSI and the mailbox, and on chasing counterparties, not on judgement. You'd welcome help that gathers and drafts, but analysts must approve, and it has to show its sources. SSI and allocation breaks, about half the volume, are the most routine." *Her correction: "Allocation is routine, but it's a rules problem, not an AI problem."*
- Next steps: she will share **a week of exported tickets** (synthetic pack: the 300 historical tickets) and introduce us to Arjun (InfoSec) and the reference data team.

---

## Live-notes buckets

**FACTS**
- About 55% of breaks are SSI mismatch or missing allocation (S). Deck shares sum to 48%: check tickets.
- 22 min is elapsed ticket time, not effort (S). Routine effort is 12 to 15 min (S).
- 20 to 25 breaks per analyst per shift (S)
- About 30% of analyst time is spent chasing counterparties (S)
- About 10% of drafts are corrected by a senior before sending (S)
- 4 to 6 bad SSI records per week, with a 1 to 2 day fix by the reference data team (S)
- Settlement Core: flat file 18:00 IST in, response by about 20:00 (S)
- Counterparty emails are free-form and include forwarded chains (S)

**ASSUMED**
- Mailbox search is the biggest single block of hands-on time (A, time a sample of 20 tickets)
- Allocation breaks can be fixed by rules, without an LLM (A, she believes so: verify the logic)
- A cited source is needed for analyst trust (A, test in the Sprint 2 demo)

**UNKNOWN**
- Breakdown of effort vs waiting time by break type -> ticket data (run the baseline check)
- How many SOPs are stale or contradictory -> ops wiki owner, TBC
- Infosec's requirements for mailbox access -> Arjun (InfoSec)
- Is the 10% senior-correction rate tracked anywhere, or is it a feeling? -> ops lead
- Night-shift volumes and practices -> night-shift lead, not yet interviewed

**QUOTES**
- "My analysts know what they are doing."
- "Is this about reducing my team?"
- "Subject lines are useless."
- "If it's wrong once on an account number, nobody touches it again."
- "Allocation is routine, but it's a rules problem, not an AI problem."
- "Infosec will never agree to an AI reading the mailbox."

**PEOPLE**
- Priya Nair, Ops team lead (cautious, detail owner; worried about headcount)
- Arjun (InfoSec). **New, add to the map.** Concerned about where data goes.
- Reference data team. **New, add to the map.** They own SSI fixes.
- Night-shift lead. **New, not yet interviewed.**
- Ops wiki / SOP owner. **Unknown, find out.**

## Pain points (raw, for the 1.2 log)
| Pain point | Evidence | First tag guess |
|---|---|---|
| Searching the shared mailbox for SSI change notices | About 5 min per SSI break (S) | RAG/agent over emails: test |
| Re-keying the same data across 3 systems | Walk-through | Agent tools (read-only lookups) |
| Drafting counterparty emails from personal templates | About 4 min (S), 10% corrected (S) | LLM drafting + human approval |
| Chasing unmatched confirmations | About 30% of time (S) | Workflow / RPA chase, **not an agent** |
| Allocation split errors | About 20% of breaks (deck) | **Rule, not an agent** |
| Stale or contradictory SOPs | SOP-01 vs custodian runbook | Content fix + RAG with citations |
| Corporate actions take senior time | 40+ min (S) | RAG-heavy agent: later |

## Observer checklist
- [x] Open  [x] Walk the case  [x] Quantify  [x] Constraints  [x] Success  [x] Close with playback
- **Best question heard:** "Walk me through the last break you handled, step by step." It surfaced the gap between effort and elapsed time.
