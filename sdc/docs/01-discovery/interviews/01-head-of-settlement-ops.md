# Interview 1: Head of Settlement Operations (sponsor)

> SYNTHETIC. Fictional persona for a role-played discovery interview.

| | |
|---|---|
| Interviewee | Rajiv Menon (fictional), Head of Settlement Operations, Northbridge Securities |
| Date / length | Day 2, 15 min |
| Lead interviewers | Client Lead (lead), Solution Architect |
| Note-taker | Trust and Eval |
| Observers | All teams. Question cards were passed in by AI Builder and Platform. |
| Stance (pre-interview) | Champion; wants "full automation" |

## Interview plan: what we most needed to learn
1. What "full automation" means to him in practice, and what must never happen.
2. Which outcome he will judge the pilot on (fails, cost, headcount, risk).
3. Budget envelope and decision process for pilot-to-scale.

Ranked questions (none of them names a solution):
1. What happens on the desk when a break appears?
2. What would a good normal Tuesday look like a year from now?
3. What is the worst thing that happens if a break is handled wrongly?
4. How will you know, in numbers, that the pilot worked?
5. Who else has to say yes before this goes live? *(card from Platform)*

---

## Arc notes

### 1. Open
- Purpose and 15-minute timebox stated; note-taking agreed. He asked that we "keep it high level, my team lead has the detail".

### 2. Walk the case
- Asked about the last break that reached him personally: a large ETF sell to a European custodian failed on settlement date because of a **stale SSI**. The counterparty had changed custodian accounts and emailed the change, but the email sat in a shared mailbox.
- Result: fail penalty, overnight funding cost and an angry client call to him. "I heard about it from the client before I heard about it from my team."
- He cannot say how long the break was open before it was spotted. -> ops lead

### 3. Quantify
- About **40,000 trades/day (S)**; about **1,200 breaks/day (S, ops dashboard)**.
- About **35% escalated (S, ticket tags)**. "Too many of those are things a junior should close."
- About **6% still open after T+2 (S, ageing report)**. He wants this halved.
- Mean handling time **22 min/break (S, ticket timestamps)**. He did not know whether that is effort or elapsed time. -> ops lead
- Loaded analyst cost: **"about ₹12 a minute" (S, Finance figure he quoted from memory)**. This conflicts with the ₹20/min (A) in our deck. -> Finance via sponsor
- Fail penalties and funding cost per month: "material", no figure given. -> Finance
- Team size: **"about 45 analysts across two shifts" (S)**.
- Share of breaks that are "routine": **"most of them" (S)**. When pushed: "I'd have to check. Ask the team lead."

### 4. Constraints
- Moving to a shorter settlement cycle: "the window to fix things is shrinking, and next year it is worse."
- Budget: will set a pilot cap **after seeing a cost model**. No number today.
- "I don't want a science project. I want something live on the desk in one quarter."
- Data must stay in the **approved AWS region (S)**. "Infosec will ask you that first."
- He accepts that compliance has a veto on anything outbound. "Talk to her early."

### 5. Success and close
- Success words heard: **"fewer fails"**, **"lower cost per break"**, **"no new risk"**, **"analysts stop doing copy-paste"**, **"fully automated"**.
- Unpacking "full automation":
  - FDE: What would full automation look like on a normal Tuesday?
  - Head: Analysts would not touch routine breaks.
  - FDE: Which breaks count as routine?
  - Head: The ones that follow the SOP, I think.
  - FDE: About how many is that?
  - Head: I'd have to check.
  - FDE: What's the worst that happens if one is handled wrongly?
  - Head: A fail. Penalties, and a client on the phone. Or worse, we pay to the wrong account.
- Follow-up: *If a person approved the copilot's work in two minutes instead of doing 20 minutes of digging, would that count?* He said **"If it really cuts handling time and fails, I can live with an approval click."** This is the key signal that a human-in-the-loop design can still satisfy him.
- **Playback (three sentences, accepted):** "You want fewer fails and a lower cost per break within one quarter, without adding risk. 'Full automation' mainly means analysts stop doing routine digging and copy-paste, and you would accept a human approval step if it measurably cuts handling time. Before you set a budget you need a cost model, and compliance must be comfortable."
- Next steps: he will introduce us to Finance for the loaded cost and the fail-penalty figures, and he wants a 10-minute readout on Day 6.

---

## Live-notes buckets

**FACTS**
- About 40,000 trades/day (S)
- About 1,200 breaks/day (S, ops dashboard)
- About 35% escalated to senior or compliance (S, ticket tags)
- About 6% open after T+2 (S, ageing report)
- 22 min mean per break (S, ticket timestamps). Not yet known whether this is effort or elapsed time.
- About 45 analysts, two shifts (S)
- Data must stay in the approved AWS region (S)

**ASSUMED**
- Most breaks follow an SOP (A, check tickets)
- Routine breaks can be handled with an approval click (A, test with ops lead and compliance)
- Halving the T+2 ageing rate is realistic within the pilot (A)

**UNKNOWN**
- What share of breaks is "routine" -> ops lead
- Loaded analyst cost per minute: ₹12 (S) or ₹20 (A)? -> Finance
- Monthly fail-penalty and funding cost -> Finance
- Pilot budget cap -> sponsor, after the cost model
- How long the stale-SSI break was open before someone spotted it -> ops lead

**QUOTES**
- "I want this fully automated by next quarter."
- "I heard about it from the client before I heard about it from my team."
- "I don't want a science project."
- "If it really cuts handling time and fails, I can live with an approval click."

**PEOPLE**
- Rajiv Menon, Head of Settlement Ops (sponsor, champion)
- Ops team lead (detail owner)
- Compliance officer ("talk to her early")
- Finance contact, name TBC (cost figures). **New stakeholder: add to the map.**
- Infosec (raised indirectly)

## Pain points (raw, for the 1.2 log)
| Pain point | Evidence | First tag guess |
|---|---|---|
| SSI change emails sit unseen in a shared mailbox | Last escalated fail | Workflow (email triage) + rule |
| Too many escalations for simple breaks | 35% escalated (S) | Agent/RAG candidate, to be tested |
| Sponsor hears about fails from clients first | Quote | Deterministic alert, not an agent |

## Observer checklist
- [x] Open  [x] Walk the case  [x] Quantify  [x] Constraints  [x] Success  [x] Close with playback
- **Best question heard:** "What is the worst thing that happens if one is handled wrongly?"
