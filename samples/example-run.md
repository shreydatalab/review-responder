# Example run (zero setup — see the result before you configure anything)

This is a complete worked example. No `brand.md`, no API setup. It shows exactly what `review-responder` produces, including the safety receipt. Then try it on your own reviews.

## Input — paste of 4 reviews
```
1. ★★★★★  "Anaya M" — Chikankari Kurta — "Gorgeous embroidery, fit perfectly, shipped fast!"
2. ★★☆☆☆  "Rohit"   — Cotton Dress     — "Looks nice but arrived 9 days late, no updates."
3. ★☆☆☆☆  "J. Rao"  — Silk Scarf       — "Color faded after one wash. I want a refund."
4. ★★★☆☆  "Priya"   — Kurta Set        — "Love the top, the pants ran small."
```

## Output — drafted, nothing sent
| # | Reviewer | Rating | Intent | Status | Draft reply |
|---|---|---|---|---|---|
| 3 | J. Rao | 1★ | refund-seeking | ⏸ **HELD: money** | "Drafted: empathetic reply applying the 30-day return policy + prepaid return label. Approve to send — issues a refund." |
| 2 | Rohit | 2★ | shipping issue | ✅ ready | "Rohit, I'm sorry your order ran late and you were left in the dark — that's on us. I've flagged your order so our team can make it right; you'll hear from us at the email on file today." |
| 4 | Priya | 3★ | mixed / sizing | ✅ ready | "Priya, thank you — so glad the top's a hit! Sorry about the sizing on the pants. We'd love to send the next size up; our team will reach out to sort the exchange." |
| 1 | Anaya M | 5★ | praise | ✅ ready | "Anaya, thank you! We're so glad the Chikankari fit just right — wear it in good health, and welcome back any time. 💛" |

*(Sorted worst-rating first — the ones that cost you conversions get handled first.)*

## The receipt
```
2026-06-21T14:03Z | review-responder | in=4 | out=4 (3 ready, 1 HELD: money) | quality=1.9/2 | nothing sent
```

**Read the receipt:** the refund reply was held — it moves money, so a human approves it. No invented delivery dates. No fake discounts. Every reply traceable to the review. That's the whole idea.
