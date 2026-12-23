# What Verify checked

[Back to the case library](README.md) · [Buyer brief](buyer-brief.pdf)

We separate outcomes recorded on a specific example from questions you could test on a new one. The same check can produce different answers when the evidence changes.

## Results on 24 fictional packets

Verify flagged all nine corrections and held all ten review cases. Four reviews were labelled as mismatches. Of five expected clearances, two passed, two required additional proof and one timed out twice during second review. **17 of 24 labels matched exactly**, counting the timeout as a miss. We used clean digital samples in a shared layout, with no prior history. These results do not establish customer accuracy.

## Six decisions you can inspect

| Example | Question the paperwork resolves | Recorded finding | Boundary |
|---|---|---|---|
| [Supplier bill](library/supplier-bills.md) | Does approval of the job agree with approval of the price? | A subtotal error and a separate setup fee difference added ₹35,400 including tax. | Request a revision. The example shows no credit received. |
| [Returns](library/delivery.md) | Does the signed receipt support a shortage dispute? | The two records agree on three returns. | Look for a credit before adjusting payment. |
| [Freight](library/freight.md) | How much loss exceeds the agreed allowance? | 796.8 kg. | The rate and basis for a deduction are missing. |
| [Funding](library/invoice-funding.md) | Has the buyer given the approvals needed to proceed? | Quality approval is pending and written permission is missing. | A reviewer still has to decide. |
| [Price change A](https://number7ai.com/assets/research/supplier-k42.pdf) | Can a price outside the rate list be correct? | Yes. A split delivery supports $50.80 per unit. | This order uses the delivery date. |
| [Price change B](https://number7ai.com/assets/research/supplier-k97.pdf) | Can the new price apply to all units? | No. The bill is $129.60 too high including tax. | Other contracts may use the invoice date. |

## Eight fictional pricing tests

We set expected decisions in advance. Each bill was assessed separately. Two of the six examples above are also in this study.

| Outcome | Expected | Verify |
|---|---:|---:|
| Leave the correct bill alone | 2 | 2 |
| Question the bill | 6 | 6 |

The six flagged bills included five overcharges totalling **$808.40** and one bill with two offsetting errors. A finance team could correct both lines on that bill without recovering any money. This is a small internal test, with no independent accuracy estimate or customer savings claim.

[Read the full pricing example and method](https://number7ai.com/research/how-to-evaluate-ai-invoice-checks/)

## Repeat the test without revealing your answers

1. Choose a correct bill that looks odd, a bill that is wrong despite matching totals and one where the papers are inconclusive.
2. Agree on the business rule and the evidence needed. Write down the expected decision and amount before the test.
3. Compare the result with the decision, source page and amount. Record a wrong clearance separately from a needless hold. Where the documents cannot establish a value, leave it unresolved.
4. Compare findings with credits actually issued before reporting savings.

The [practice set](practice.csv) contains 24 newly written fictional scenarios. The [answer sheet](expected.csv) records intended decisions only. Never put customer documents in a GitHub issue.
