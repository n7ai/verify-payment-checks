# What Verify checked

[Back to the case library](README.md) · [Buyer brief](buyer-brief.pdf)

We separate outcomes recorded on a specific example from questions you could test on a new one. The same check can produce different answers when the evidence changes.

## Four timed examples

Each example has three pages. Verify found a difference in three cases and asked a person to review one. These are four of the six worked examples in the library.

| Open the documents | What needed attention | Time |
|:---|:---|---:|
| [Supplier bill](documents/V01.pdf) | Two separate errors raised the bill by ₹35,400 including tax. | 68 s |
| [Delivery](documents/V02.pdf) | The buyer returned three boxes. Check for a ₹12,744 credit. | 85 s |
| [Invoice funding](documents/V04.pdf) | The buyer had received the goods but had yet to approve their quality. | 86 s |
| [Freight](documents/V03.pdf) | 796.8 kg over the limit. A rate was missing, so the deduction was unclear. | 92 s |

These four runs averaged **83 seconds per case**. Timing varies with the documents. The four runs are separate from the 24 tests below.

## Results on 24 sample cases

Each column is a separate run of all 24 cases. We checked the same PDFs against the same answer key. The latest run used different instructions for at least the supplier credit example. The results reflect the whole setup, including those instructions.

| Measure | Original | Earlier v2 | Latest v2 |
|:---|---:|---:|---:|
| Finished with a decision | 23/24 | 24/24 | 24/24 |
| Cases needing attention cleared in error | 0/19 | 0/19 | 0/19 |
| Correct bills cleared | 2/5 | 2/5 | 4/5 |
| Correct clear-or-hold decisions | 21/24 | 21/24 | 23/24 |
| Exact decisions | 17/24 | 16/24 | 18/24 |

**What changed?** Verify cleared [a $120 port fee](https://n7ai.github.io/verify-payment-checks/#V16) and [a $3,300 final invoice](https://n7ai.github.io/verify-payment-checks/#V09) that the earlier v2 run held. The credit example assumes the $300 credit reverses earlier billing. A permanent price reduction would change the answer.

**How we scored it.** A timeout earns no credit. An error and a request for review both hold payment. The exact score distinguishes them. Five cases differed on that distinction. One correct case was held for a return slip.

These prepared samples use a common layout. The scores describe this test only. They cannot predict accuracy or savings on customer documents.

## Six decisions you can inspect

| Example | Question the paperwork resolves | Recorded finding | Boundary |
|---|---|---|---|
| [Supplier bill](library/supplier-bills.md) | Does approval of the job agree with approval of the price? | A subtotal error and a separate setup fee difference added ₹35,400 including tax. | Request a revision. The example shows no credit received. |
| [Returns](library/delivery.md) | Does the signed receipt support a shortage dispute? | The two records agree on three returns. | Look for a credit before adjusting payment. |
| [Freight](library/freight.md) | How much loss exceeds the agreed allowance? | 796.8 kg. | The rate and basis for a deduction are missing. |
| [Funding](library/invoice-funding.md) | Has the buyer given the approvals needed to proceed? | Quality approval is pending and written permission is missing. | A reviewer still has to decide. |
| [Price change A](https://number7ai.com/assets/research/supplier-k42.pdf) | Can a price outside the rate list be correct? | Yes. A split delivery supports $50.80 per unit. | This order uses the delivery date. |
| [Price change B](https://number7ai.com/assets/research/supplier-k97.pdf) | Can the new price apply to all units? | No. The bill is $129.60 too high including tax. | Other contracts may use the invoice date. |

## Eight sample bills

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

The [practice set](practice.csv) contains 24 sample cases. The [answer sheet](expected.csv) records intended decisions only. Never put customer documents in a GitHub issue.


## Review workload

An [earlier comparison](https://number7ai.com/research/130-packet-llm-vs-deterministic-benchmark/) reported 68 referrals for human review with AI alone and 28 with Verify across 130 cases and 740 pages. The original case list still needs checking. These counts cannot tell us how many decisions were right or how much time a team saved.
