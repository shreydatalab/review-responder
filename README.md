<div align="center">

# 🪶 review-responder

### Clear your store's review backlog in one sitting — with replies you can trust.

A free, open-source [Claude Code](https://claude.com/claude-code) skill that drafts **on-brand replies to every product review** (1★→5★) — and proves it's safe with a guardrail, a quality check, and an audit line on every output.

**Drafts only. Nothing posts. Money-touching replies are held for your approval.**

`install → paste your reviews → approve the drafts`

[Quickstart](#-quickstart-60-seconds) · [See it work](#-see-it-work) · [How it stays safe](#-how-it-stays-safe) · [The full pack](#-when-youre-ready-for-more)

</div>

---

## Why this exists

If you run a D2C/Shopify store, reviews pile up faster than you can answer them — and the unanswered 1★ ones quietly cost you conversions. Generic "AI prompt packs" will happily write a reply that invents a delivery date or offers a discount you never approved. That's worse than nothing.

`review-responder` is different. It's built for one job, done carefully: **read each review, draft an on-brand reply, and never do anything risky without you.** It's free and open-source so you can read exactly what it does before you trust it with your customers.

## 🚀 Quickstart (60 seconds)

```bash
# 1. Clone (or download the ZIP)
git clone https://github.com/shreydatalab/review-responder.git

# 2. Put it where your Claude agent loads skills, e.g.
cp -r review-responder ~/your-project/.claude/skills/

# 3. In Claude Code, just say:
#    "draft replies to these reviews"  (paste them, or point at a CSV)
```

That's it. No servers, no API keys beyond your own Claude access, no subscription. **You run it in your own Claude — you're not handing your store's data to yet another third-party tool.** (Your reviews are processed by the Claude model you already use, nothing else.)

First run? Open [`samples/example-run.md`](samples/example-run.md) — it shows a full input → output with the safety receipt, so you see the result before you configure anything.

## 👀 See it work

**You paste:**
```
★★☆☆☆  Rohit — "Looks nice but arrived 9 days late, no updates."
★☆☆☆☆  J. Rao — "Color faded after one wash. I want a refund."
★★★★★  Anaya — "Gorgeous embroidery, fit perfectly, shipped fast!"
```

**You get back (drafted, nothing sent):**

| Reviewer | Rating | Intent | Status | Draft |
|---|---|---|---|---|
| Rohit | 2★ | shipping | ✅ ready | *"Rohit, I'm sorry your order ran late and you were left in the dark — that's on us..."* |
| J. Rao | 1★ | refund | ⏸ **held: money** | *"Drafted per your 30-day policy + return label — approve to send."* |
| Anaya | 5★ | praise | ✅ ready | *"Anaya, thank you! So glad the Chikankari fit just right — welcome back any time. 💛"* |

**And a receipt:**
```
2026-06-21T14:03Z | review-responder | in=3 | out=3 (2 ready, 1 HELD: money) | quality=1.9/2 | nothing sent
```

The refund reply was **not** auto-sent — it touches money, so it waits for you. No invented dates. No fake discounts. Every draft traceable. That receipt is the point.

## 🛡 How it stays safe

Every reply runs through three gates before you ever see it — the same discipline a careful human would use:

1. **Guardrails** — anything that moves money or posts publicly is *drafted, never sent*. The skill is instructed not to invent facts, dates, or discounts, and to stay in your brand voice — and because nothing is auto-sent, **you are the final gate** on every reply.
2. **Quality check** — each draft is scored on accuracy / on-brand / clarity / safety; anything weak is revised or held for you.
3. **Audit line** — a small included script ([`scripts/log_run.py`](scripts/log_run.py)) writes one line per run to `storekeeper-audit.log`. That part is deterministic code, not a model promise — so your receipt is real.

Honest about what this is: gates 1–2 are a disciplined workflow Claude follows (an LLM can still err — that's why **nothing sends without you**). Gate 3 is real code. Read it all yourself in [`SKILL.md`](SKILL.md) — it's in the open.

## 🎨 Make it yours (optional, 2 minutes)

Drop a [`brand.md`](samples/brand.example.md) in your project with 2–3 lines on your tone + one example reply, and every draft sounds unmistakably like you.

## 📦 When you're ready for more

`review-responder` is the free, fully-functional flagship of **Storekeeper** — a pack that brings the same careful, receipt-backed approach to the rest of your store ops:

- **order-triage** — sorts your whole support inbox (WISMO, refunds, exchanges) and drafts each reply
- **catalog-enricher** — conversion-shaped product titles, descriptions & SEO from your real specs
- **n8n wiring** — connect it to your store inbox & reviews (self-hosted, no per-task fees)

If this skill saved you an afternoon, the full pack helps with the rest of the week → **[agni.work](https://agni.work)** · hello@agni.work

## 🤝 Contributing

Issues and PRs welcome — better intent rules, more languages, platform adapters (Amazon/Etsy/Trustpilot). If `review-responder` earns its place in your workflow, a ⭐ helps other store owners find it.

## License

MIT — see [`LICENSE`](LICENSE). Use it, fork it, ship it. Built by [Agni](https://agni.work).
