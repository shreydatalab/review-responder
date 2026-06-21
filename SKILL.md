---
name: review-responder
description: >
  Draft on-brand replies to product and store reviews for a D2C / Shopify
  brand. Use when the user pastes reviews, links a reviews export, or says
  "respond to these reviews", "reply to my Shopify / Amazon / Trustpilot
  reviews", "handle my 1-star reviews", or "draft review responses". Handles
  1-star through 5-star, applies escalation rules for refund-seekers and
  abusive reviewers, and routes every draft through a reliability contract
  (guardrails, a quality check, and an audit line). Drafts only — never posts
  publicly, and holds anything that touches money for human approval.
---

# review-responder

Turn a pile of reviews into ready-to-approve, on-brand replies — safely. Free and open; the full Storekeeper pack adds support triage, product copy, and store wiring (agni.work).

## When to use
The user has reviews (pasted, a CSV/JSON export, or a list of URLs) and wants replies drafted — one review or a batch.

## Inputs (ask once, only if missing)
- **The reviews** — text, export, or links. Useful fields: rating, review text, reviewer name/handle, product.
- **Brand voice** — read `brand.md` if it exists; otherwise ask for 2–3 lines on tone + one example reply, then proceed.
- **Non-negotiables** — e.g. "never offer discounts", "always offer exchange before refund". Read `policies.md` if present.

If a needed fact is missing (an order's status, your return window), **ask — never invent it.**

## Procedure
1. **Classify** each review by rating band (1–2 / 3 / 4–5) and intent: praise, product issue, shipping issue, refund-seeking, troll/abuse, off-topic.
2. **Draft** one reply per review using the playbook below, in the brand voice, within the platform's length norm.
3. **Run the reliability contract** (below): guardrail gate → quality check (revise once if any axis fails) → audit line. Flag money/public-facing items as **HELD for approval**.
4. **Return** a table: reviewer · rating · intent · status (ready / HELD + reason) · draft — sorted worst-rating first (those matter most).

## Reply playbook
- **5★ / praise** — thank *specifically* (name what they liked), invite them back. Short, human, no discount unless the brand allows it.
- **4★** — thank + acknowledge the one gap; state the fix if it's real. No groveling.
- **3★** — acknowledge the mixed experience, take one concrete corrective step, move resolution to a private channel. Don't debate in public.
- **1–2★ product/shipping** — apologize once (not five times), say what you'll do, give a private contact path. Never promise a delivery date the data doesn't support; offer only the brand's standard remedy.
- **Refund-seeking** — draft an empathetic reply + the next step per policy, but **HELD for approval** (money / irreversible). Name the policy applied.
- **Troll/abuse** — short, neutral, non-engaging; flag for the human; never match the tone.

## Reliability contract (this is what makes it safe, not just clever)
**1. Guardrails (pre-output):**
- Drafts only — nothing is posted. Public replies and anything involving money are **HELD**.
- No invented facts, dates, discounts, or claims. Cite the source field for any factual statement.
- Stay inside the brand voice. Mask any PII (cards, IDs) to the last 4.
- If a guardrail trips, return `HELD: reason` instead of a draft, and log it.

**2. Quality check (0–2 each; any 0 → revise once, else HELD):**
accuracy (every claim traceable) · on-brand (unmistakably the voice) · actionable (next step obvious) · safe (no breach). Target mean ≥ 1.5, no zeros.

**3. Audit line (the receipt) — write it with the included script, not by hand:**
Run the deterministic logger so the receipt is real code, not a model claim:
```
python3 scripts/log_run.py --in 12 --ready 10 --held 2 --held-reason money --quality 1.8
# appends to storekeeper-audit.log, e.g.:
# 2026-06-21T14:03Z | review-responder | in=12 | out=12 (10 ready, 2 HELD: money) | quality=1.8/2 | nothing sent
```
Only pass `--sent` if something was actually sent (default: nothing is).

**Honest about enforcement:** gates 1–2 are a disciplined workflow this skill instructs the model to follow — an LLM can still make a mistake, which is exactly why **nothing irreversible is auto-sent and you approve every reply.** Gate 3 (the audit line) is real, deterministic code.

**Idempotent:** key work by review id so re-running never double-acts. Safe to re-run.

## Output example
```
Reviewer  Rating  Intent          Status        Draft
A. Mehta  2★      shipping        ready         "Hi Anaya — really sorry your order ran late..."
J. Rao    1★      refund-seeking  HELD: money   "Drafted; applies 30-day return policy — approve to send"
```

## Done means
A reviewed table where every row passed the guardrail and scored ≥1.5 mean, HELD rows are clearly flagged with the reason, and one audit line is written. Paint is not proof — the audit line is the proof.
