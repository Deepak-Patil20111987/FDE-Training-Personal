# Discovery interviews: Northbridge Securities (synthetic)

> **SYNTHETIC DATA.** Northbridge Securities is fictional. These notes simulate the Day 2 role-played interviews (Lab 3) for increment 1.3. No real client data is used.

| # | Stakeholder | Likely stance | Lead interviewers | Notes |
|---|---|---|---|---|
| 1 | Head of Settlement Operations (sponsor) | Champion, wants "full automation" | Client Lead, Solution Architect | [01-head-of-settlement-ops.md](01-head-of-settlement-ops.md) |
| 2 | Ops team lead | Cautious about adoption | Client Lead, AI Builder | [02-ops-team-lead.md](02-ops-team-lead.md) |
| 3 | Compliance officer | Gatekeeper | Client Lead, Trust and Eval | [03-compliance-officer.md](03-compliance-officer.md) |

## Note conventions (from the Day 2 deck)

- **Buckets:** FACTS · ASSUMED · UNKNOWN · QUOTES · PEOPLE
- **Every number is marked:** **(S)** said in the interview · **(M)** measured from data · **(A)** assumed by the team
- **Arc:** 1 Open → 2 Walk the case → 3 Quantify → 4 Constraints → 5 Success and close (playback, next steps)
- `-> name` after an unknown means the person who can answer it.

## Things to watch for in synthesis (Lab 4)

The notes include tensions on purpose, so synthesis has something to resolve:

- **"Full automation" vs four-eyes.** The sponsor wants full automation, but compliance requires human approval on every outbound message.
- **Share of routine breaks.** The sponsor says "most" breaks are routine (S). The ops lead estimates about 55% (S).
- **Analyst cost per minute.** The Day 2 deck assumes ₹20/min (A). The sponsor's figure from Finance is ₹12/min (S). Confirm the real figure before building the cost model.
- **22 minutes per break.** This is elapsed ticket time, not effort. The ops lead says hands-on effort is lower and waiting on counterparties is higher.
- **Infosec.** The ops lead says "Infosec will never agree". The right response is to ask who to speak to and what they would need to see, not to work around them.
