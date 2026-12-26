[![Would you pay this bill? The order says ₹60,000 for setup. The bill says ₹75,000.](cover.png)](https://n7ai.github.io/verify-payment-checks/#V01)

# Verify by Number7 AI · Check the bill before you pay

The work was signed off. The bill was still **₹35,400 too high**. Verify checks the bill against the order and supporting documents, shows where the figures differ and tells your team what to ask the supplier.

**[Check the signed bill →](https://n7ai.github.io/verify-payment-checks/#V01)** · [Browse 30 examples](https://n7ai.github.io/verify-payment-checks/) · [See the test results](#how-did-verify-do)

## Would the right bills go through?

**Verify flagged all 19 cases that needed attention and cleared 4 of 5 correct bills** in our latest test of 24 sample cases across 71 pages.

| What a finance team needs to know | Verify v2 |
|:---|:---|
| Did it catch the billing errors? | **9 of 9** flagged. |
| Did it stop when a person needed to decide? | **10 of 10** held for attention. |
| Did it create extra work? | **1 extra hold**. Verify asked for a signed return slip even though the quantities matched. |

**23 of 24 decisions (95.8%)** matched the answer key on whether to clear or hold. The library also includes six worked examples outside this score.

## Where did the extra ₹35,400 come from?

The supplier charged **₹10,05,360**. The signed certificate confirms the work was done. Two other pages tell you what it should cost.

| What the documents show | Extra charge |
|:---|---:|
| Page 1 shows ₹8,52,000. The lines add up to ₹8,37,000. | ₹15,000 |
| Page 2 sets the fee at ₹60,000. The bill says ₹75,000. | ₹15,000 |
| Tax at 18% on the extra ₹30,000 | ₹5,400 |
| **Total to take off the bill** | **₹35,400** |

**What to ask the supplier** — “Please correct the setup fee, add the lines again and send a revised bill for ₹9,69,960.”

[See all three pages](documents/V01.pdf) · [Get the one-page summary](buyer-brief.pdf)

## Which payment are you checking?

Choose a question to open the paperwork. Each example shows what Verify found and what your team can do next.

| Open an example | What Verify found |
|:---|:---|
| [Can a correct total hide errors?](https://n7ai.github.io/verify-payment-checks/#V07) | One item cost **$60 too much**, another **$60 too little**. |
| [Were all 80 units received?](https://n7ai.github.io/verify-payment-checks/#V15) | A receipt appeared twice. It proved delivery of **40 units**. |
| [Can we deduct the weight loss?](https://n7ai.github.io/verify-payment-checks/#V03) | **796.8 kg** over the limit. The contract gave no price per kg. |
| [How much is still owed?](https://n7ai.github.io/verify-payment-checks/#V22) | A **₹25,000** credit cut the balance to **₹4,25,000**. |
| [Did the factory get the full load?](https://n7ai.github.io/verify-payment-checks/#V26) | It accepted **300 kg less** than billed. That’s **₹12,000** before tax. |
| [Did we pay an advance?](https://n7ai.github.io/verify-payment-checks/#V29) | The buyer already paid **$6,000**. Only **$30,000** was left. |

**Explore all 30 cases by team**

[Supplier bills (7)](library/supplier-bills.md) · [Deliveries (6)](library/delivery.md) · [Freight (5)](library/freight.md) · [Invoice funding (4)](library/invoice-funding.md) · [Factory purchases (4)](library/manufacturing.md) · [Overseas payments (4)](library/trade-payments.md)

## Give Verify a rule in plain English

“The first 100 cartons are included in the price. Pay $3 for each extra carton.”

[![Of 125 cartons, 100 were included. Only 25 cost extra. The carrier charged $375 instead of $75. Ask for a $300 correction.](library/freight-rule.svg)](https://n7ai.github.io/verify-payment-checks/#V17)

[Check the agreement, dispatch record and bill →](https://n7ai.github.io/verify-payment-checks/#V17)

## How did Verify do?

A team deciding whether to pay needs to know two things. Can the bill go through? If it needs attention, is there a proven error or an open question?

| Decision | Latest sample run |
|:---|:---|
| Clear or hold | **23 of 24** matched. [One returned carton](https://n7ai.github.io/verify-payment-checks/#V11) led to an extra hold. |
| Clear, request a correction or ask for review | **18 of 24** matched exactly. In five cases Verify flagged an error where the key called for review. |

For example, [a second scan of the same receipt](https://n7ai.github.io/verify-payment-checks/#V15) accounted for only 40 of 80 billed units. Both decisions held the payment. The buyer still needed proof of the other 40.

We tested the same 24 sample PDFs against a fixed answer key. Instructions differed between runs. Results on your own bills may vary.

[How we scored the tests](evidence.md) · [Try the questions](practice.csv) · [Compare your answers](expected.csv) · [Browse all 24 answers on Hugging Face](https://huggingface.co/datasets/Number7AI/verify-payment-checks)

## Raw VLM APIs vs. Verify · 20 Real Public FOIA Invoices

**Can’t engineers just send invoice PDFs straight to GPT, Claude, or Gemini’s API?** We tested 7 raw single-shot VLM APIs (zero hints, no browser agent tools) on 20 real public FOIA PDFs from our [100-invoice public records audit](https://n7ai.github.io/verify-payment-checks/public-100.html) (`7` verified errors, `11` clean multi-page bills, `2` bonus timesheet slips):

| System | Verified errors caught (of 7) | False alarms (of 11 clean) | Failures | Raw API cost (20 PDFs) |
|:---|---:|---:|---:|---:|
| **Verify (medium profile)** | **7 / 7 (100%)** | **0 / 11 (0%)** | **0** | — |
| Raw `openai/gpt-5.6-terra` | 5 / 7 (71%) | 0 / 11 (0%) | 1 | $0.65 |
| Raw `anthropic/claude-opus-5.6` | 4 / 7 (57%) | 0 / 11 (0%) | 0 | $0.88 |
| Raw `qwen/qwen3-vl-235b` | 4 / 7 (57%) | 4 / 11 (36%) | 7 | $0.01 |
| Raw `google/gemini-3.8-flash` | 3 / 7 (43%) | 1 / 11 (9%) | 0 | $0.30 |
| Raw `anthropic/claude-sonnet-5.6` | 3 / 7 (43%) | 0 / 11 (0%) | 0 | $0.48 |
| Raw `openai/gpt-5.4` *(exact hits)* | 3 / 7 (43%) | 5 / 11 (45%) | 0 | $0.30 |
| Raw `google/gemini-4-neon` *(8K cap)* | 3 / 7 (43%) | 0 / 11 (0%) | 11 | $2.10 |

- Every model caught obvious page-1 math ([E1](https://n7ai.github.io/verify-payment-checks/public-100.html#err1)). They fell apart on cross-page gaps behind *"approved"* stamps ([E3](https://n7ai.github.io/verify-payment-checks/public-100.html#err3)), supporting-log checks ([E4](https://n7ai.github.io/verify-payment-checks/public-100.html#err4)), division typos ([E5](https://n7ai.github.io/verify-payment-checks/public-100.html#err5)), penny drift ([E6](https://n7ai.github.io/verify-payment-checks/public-100.html#err6)), and future-dated labor ([E7](https://n7ai.github.io/verify-payment-checks/public-100.html#err7)).
- On one clean `$13,257.50` invoice (`6301725`), raw `gemini-3.8-flash` invented a `$508.00` sum gap and raw `gpt-5.4` misread `4 hour` as `1 hour` — **Verify returned `PASS` with `$0.00` discrepancy.**

**[Read the full case-by-case matrix & raw failure logs →](https://number7ai.com/research/raw-vlm-apis-vs-verify-public-foia/)** · **[Inspect all 7 public `archive.org` PDFs →](https://n7ai.github.io/verify-payment-checks/public-100.html)**

## More results

| Test | What happened |
|:---|:---|
| [Eight price checks](https://number7ai.com/research/how-to-evaluate-ai-invoice-checks/) | Verify flagged six incorrect bills and cleared two correct ones. Five were **$808.40** too high in total. On the sixth, two errors cancelled out. |
| [100 public government invoices](https://n7ai.github.io/verify-payment-checks/public-100.html) | Audited 100 real FOIA/public invoice PDFs (246 pages) — **7 visually verified clerical errors** with permanent Internet Archive links. |
| [Four timed examples](evidence.md) | **68–92 seconds** per case across 12 pages. Timing depends on the documents. |

These tests overlap with the library. We count each set separately. [Read the earlier study on review workload](evidence.md#review-workload).

## Run your own 24-case check

Give reviewers [the questions](practice.csv) first. Ask them to clear the payment, request a correction or ask for more evidence. Then open [the answer key](expected.csv). Count exact answers separately from decisions to clear or hold. Both a correction and a review put the payment on hold.

These short exercises leave out page layout and handwriting. The published Verify results came from the PDFs. [Reuse the two tables with attribution](DATA-LICENSE.md) · [Cite the benchmark](CITATION.cff) · [Foundation-model eval harness](eval/README.md)

## Try it on bills you’ve already paid

**[Book a 30-minute call →](https://number7ai.com/48-hour-ugly-packet-test/)**

We’ll check up to **10 bills free** and share the results within **48 business hours** of receiving the agreed documents and rates. We can sign a confidentiality agreement first.

Please keep customer documents off GitHub. We’ll agree on a private way to share them during the call.
