[![Would you pay this bill? The order says ₹60,000 for setup. The bill says ₹75,000.](cover.png)](https://n7ai.github.io/verify-payment-checks/#V01)

# Verify by Number7 AI · Check the bill before you pay

The work was signed off. The bill was still **₹35,400 too high**. Verify checks the bill against the order and supporting documents, shows where the figures differ and tells your team what to ask the supplier.

**[Check the signed bill →](https://n7ai.github.io/verify-payment-checks/#V01)** · [Browse 30 examples](https://n7ai.github.io/verify-payment-checks/) · [Free PDF splitter](https://number7ai.com/tools/mixed-invoice-pdf-splitter/)

**Quick jump:** [Test results](#how-did-verify-do) · [30 examples](#which-payment-are-you-checking) · [25 heavyweight FOIA binders (758p)](studies/heavyweight-25-packet-public-audit.md) · [Independent 40-invoice global audit](studies/independent-40-invoice-global-audit.md) · [Raw AI comparison](#can-a-single-ai-call-check-an-invoice) · [130-shipment study](studies/fmcg-modern-trade-pod-audit-130.md) · [Run your own check](#run-your-own-24-case-check) · [Free 10-case check](#free-10-case-check-48-business-hours)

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
| Clear or hold | **23 of 24** matched. [One documented return](https://n7ai.github.io/verify-payment-checks/#V11) led to an extra hold. |
| Clear, request a correction or ask for review | **18 of 24** matched exactly. In five cases Verify flagged an error where the key called for review. |

For example, [a second scan of the same receipt](https://n7ai.github.io/verify-payment-checks/#V15) accounted for only 40 of 80 billed units. Both decisions held the payment. The buyer still needed proof of the other 40.

We tested the same 24 sample PDFs against a fixed answer key. Instructions differed between runs. Results on your own bills may vary.

[How we scored the tests](evidence.md) · [Try the questions](practice.csv) · [Compare your answers](expected.csv) · [Browse all 24 answers on Hugging Face](https://huggingface.co/datasets/Number7AI/verify-payment-checks)

## How did the payment decisions change?

| Selected run | Completed | Correct clear or hold | Exact decision | Correct bills cleared |
| --- | --- | --- | --- | --- |
| Original | 23/24 | 21/24 | 17/24 | 2/5 |
| Earlier v2 | 24/24 | 21/24 | 16/24 | 2/5 |
| Latest v2 | 24/24 | 23/24 | 18/24 | 4/5 |

None of the three runs cleared any of the 19 cases requiring attention. The instructions differed between runs. [See what counted as a match](evidence.md).

## Can a single AI call check an invoice?

We tested **20 real public government invoices**: **7 with invoice billing errors**, **2 with attached timesheet discrepancies**, and **11 clean bills** (which should clear with zero alarms). We compared Verify against one direct API call per PDF without hinting at any error.

| System | Invoice errors caught (of 7) | Timesheet errors caught (of 2) | False alarms on clean bills (of 11) | Failed / no answer (of 20) |
|:---|---:|---:|---:|---:|
| **Verify** | **7 / 7** | 0 / 2 | **0 / 11** | **0** |
| GPT-5.6-terra | 5 / 7 | 0 / 2 | 0 / 11 | 1 |
| Claude Opus 5.6 | 4 / 7 | 0 / 2 | 0 / 11 | 0 |
| Claude Sonnet 5.6 | 3 / 7 | 0 / 2 | 0 / 11 | 0 |
| Gemini 3.8 Flash | 3 / 7 | 0 / 2 | 1 / 11 | 0 |
| GPT-5.4 | 5 / 7\* | 1 / 2 | 5 / 11 | 0 |
| Qwen3-VL-235B | 4 / 7 | 2 / 2 | 4 / 7 *(4 failed)* | 7 |
| Gemini 4 Neon | 3 / 7 | 0 / 2 | 0 / 5 *(6 failed)* | 11 |

*\*GPT-5.4 flagged 5 of the 7 invoice-error files, but pointed to unrelated lines on 2 of them. A failed run never counts as a clean bill.*

[Inspect the seven examples and the $508 false alarm](https://number7ai.com/research/raw-vlm-apis-vs-verify-public-foia/) · [Compare review workload on 130 separate cases](https://number7ai.com/research/130-packet-llm-vs-deterministic-benchmark/)

## How to check a $508 warning

The charges on [this public invoice](https://archive.org/details/6301725-Invoice-19-1004-7) add up to **$13,257.50**, exactly as printed. Check the five page totals before disputing the bill. Then try the [copying invoice](https://n7ai.github.io/verify-payment-checks/public-100.html#err1), where the line and total differ by $44.

[Follow the calculation](https://number7ai.com/research/raw-vlm-apis-vs-verify-public-foia/) · [Check the supporting shift log](https://n7ai.github.io/verify-payment-checks/public-100.html#err4)

## More results

| Test | What happened |
|:---|:---|
| [Independent 40-invoice global audit (MIT, 7 countries)](studies/independent-40-invoice-global-audit.md) | Ran blindly on [OneSmallIf's](https://github.com/onesmallif/invoice-ocr-sheets-benchmark-40) `v1.3.0` corpus (US/UK/AU/CA/DE ZUGFeRD/FR Factur-X/JP): **0 / 40 (0.00%)** Gated SFGR vs. `7.50%` for frontier single-doc LLMs; **3 / 3** hidden XML + duplicate traps caught (`0 / 3` for visual-only LLMs); `0` crashes in `~3.4s` avg. |
| [Eight price checks](https://number7ai.com/research/how-to-evaluate-ai-invoice-checks/) | Verify flagged six incorrect bills and cleared two correct ones. Five were **$808.40** too high in total. On the sixth, two errors cancelled out. |
| [100 public government invoices](https://n7ai.github.io/verify-payment-checks/public-100.html) | Audited 100 real FOIA/public invoice PDFs (246 pages) — **7 visually verified clerical errors** with permanent Internet Archive links. |
| [~130 real FMCG & modern-trade shipments (anonymized)](https://n7ai.github.io/verify-payment-checks/fmcg-130.html) ([Markdown](studies/fmcg-modern-trade-pod-audit-130.md)) | **>55%** of dispute value happened **before dispatch** (`~11%` transit damage, `~6%` short supply). Only **~32%** clean auto-close; **>5×** more verified dispute value vs. legacy OCR (`~₹7L+` vs. `~₹1.3L`). |
| [Four timed examples](evidence.md) | **68–92 seconds** per case across 12 pages. Timing depends on the documents. |

These tests overlap with the library. We count each set separately. [Read the earlier study on review workload](evidence.md#review-workload).

## Anonymized private field audits (outcome insights only — raw documents not published)

To protect client confidentiality and keep real-world edge-case suites private, raw PDFs and ledgers from our enterprise evaluations are not published. Aggregate findings across five separate private test sets:

| Private Audit Set | Scope | Key Verified Insights |
| :--- | :--- | :--- |
| **[Retail & Modern-Trade PODs (Visual Teardown ↗)](https://n7ai.github.io/verify-payment-checks/fmcg-130.html)** | `~130` delivery packets · `~740` pages (`~60%` rotated) | `0` crashes · `>55%` of dispute value started pre-dispatch (`~11%` transit damage, `~6%` short supply) · only `~32%` clean auto-close · `~25%` duplicate uploads skipped · `~15%+` split LRs missing sibling bills caught · **`>5×`** more verified dispute value vs. legacy OCR · **`59%`** fewer human referrals vs. raw AI (`28` vs. `68`). |
| **Supply-Chain Finance (Invoice Discounting)** | `22` vendor packets · `85` pages | **`0` unapproved bills falsely cleared** · `0` crashes · caught a `₹1.15L` invoice-vs-installation variance, broken tax tables, future-dated completion records, and `5` security-gate-only stamps mistaken for buyer acceptance. |
| **AP Pricing & Discount Gauntlet** | `8` multi-page vendor packets | **`8 / 8`** exact verdicts · **`6 / 6`** dollar overcharges matched to the exact cent (`$0.00` variance), including offsetting line errors with a matching invoice grand total. |
| **Live ERP Ledger & Rate-Card Cross-Check** | `4,636`-row accounting ledger + 4-table ERP DB | Read-only SQL/spreadsheet lookups proved exact 6-way GL splits on dense bills and caught duplicate ledger postings invisible on the standalone PDF. |
| **Weighbridge & Freight Scale Tickets** | `19` real-world retest packets | `0` crashes · caught a real `-200 lb` net-weight arithmetic error on an archived scale ticket and verified contract slab/detention rules. |

## Run your own 24-case check

Give reviewers [the questions](practice.csv) first. Ask them to clear the payment, request a correction or ask for more evidence. Then open [the answer key](expected.csv). Count exact answers separately from decisions to clear or hold. Both a correction and a review put the payment on hold.

Our local scorer (`eval/score.py`) also checks finding-level coverage on multi-issue traps (`V07`, `V21`, `V27`) — so a model that catches the `$500` mismatch on `V27` while missing the silent bank-account switch does not receive strict credit.

These short exercises leave out page layout and handwriting. The published Verify results came from the PDFs. [Reuse the two tables with attribution](DATA-LICENSE.md) · [Cite the benchmark](CITATION.cff) · [Score your answers locally](eval/README.md)

## Free 10-case check (48 business hours)

**[Book a 30-minute call →](https://number7ai.com/48-hour-ugly-packet-test/)**

We’ll check up to **10 bills free** and share the results within **48 business hours** of receiving the agreed documents and rates. We can sign a confidentiality agreement first.

Need to split, merge or deduplicate a messy multi-invoice PDF locally first? Try our **[free zero-upload Invoice PDF Splitter](https://number7ai.com/tools/mixed-invoice-pdf-splitter/)** — runs 100% in your browser with automatic local OCR.

Please keep customer documents off GitHub. We’ll agree on a private way to share them during the call.
