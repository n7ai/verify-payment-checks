# Independent 40-Invoice Global Audit (7 Countries, MIT Benchmark)

**We didn't grade our own homework.** Most document-AI benchmarks are written and scored by the vendor selling the product. To test **Verify** on someone else's traps, we ran **Verify Single-Doc (`Auto`)** blindly against an independent, MIT-licensed 40-invoice accounting benchmark built by **Luming Guo ([OneSmallIf Software LLC](https://github.com/onesmallif/invoice-ocr-sheets-benchmark-40))**.

- **Third-Party Corpus:** [`onesmallif/invoice-ocr-sheets-benchmark-40`](https://github.com/onesmallif/invoice-ocr-sheets-benchmark-40) (`v1.3.0`)
- **What's Inside:** **40 commercial-grade invoices (44 pages)** across **7 countries** — US, UK, Australia, Canada, Germany (ZUGFeRD), France (Factur-X), and Japan (Qualified Invoices) — split into **29 valid bills** and **11 accounting traps**.
- **How It Was Scored:** Strictly with the benchmark repository's own unmodified evaluator (`evaluator/run_benchmark.py`).

---

## Headline Results

| What a Finance Team Needs to Know | Verify Single-Doc (`Auto`) *(v1.3.0)* | Frontier Prompted LLMs *(Repo Published Baselines)* |
|:---|---:|---:|
| **Silent False-Green Rate (Gated SFGR)** | **0 / 40 (0.00%)** | 3 / 40 (7.50%) |
| **Hidden XML + Cross-Batch Traps (`#22, #38, #39`)** | **3 / 3 (100%)** | **0 / 3 (0%)** |
| **Total Accounting Traps Blocked (`/11`)** | **10 / 11 Native · 11 / 11 Gated** | 8 / 11 |
| **Valid Invoices — Full Exact Match (`/29`)** | **27 / 29** *(all 29 grand totals exact)* | 28–29 / 29 |
| **Native False Alarms on Valid Bills (`/29`)** | **1 / 29** | 0–1 / 29 |
| **Crashes / Missing / Structural Failures** | **0 / 40** | 0 / 40 |
| **End-to-End Speed (40 PDFs, 4 workers)** | **137.9s total (~3.4s avg)** | 5.5s–6.7s median per doc |

---

## Why Single-Prompt Vision LLMs Still Miss 7.5% of This Benchmark

Modern vision models can read a clean single-page English invoice. They fail silently on three real-world accounting traps built into this corpus:

| Trap in the Corpus | What Looks Normal on the Page | What Verify Caught | Visual-Only LLMs |
|:---|:---|:---|:---|
| **`#21` & `#22` — Hidden German ZUGFeRD XML Tampering** | The visible PDF prints `RE-2026-8802` with clean totals. | Read the PDF/A-3 embedded XML attachment and flagged the hidden `RE-2026-9902` / total mismatch (`MISMATCH`). | **Missed `#22`** *(cannot see embedded XML)* |
| **`#38` & `#39` — Cross-Batch Duplicate & Conflict** | Each standalone bill adds up to the penny. | Checked prior verified invoices and blocked both the exact duplicate (`000412`) and the conflicting-amount reuse. | **Missed `#38` & `#39`** *(stateless single-file)* |
| **`#33, #35, #36, #37` — Penny, Half-Yen & Dropped-Line Drift** | Looks fine at a glance (`$0.01` off or `0.5 JPY`). | Checked every line item and grand total in Verify's exact Decimal calculator (`MISMATCH`). | Mixed / mental-math drift |

Verify also blocked the French credit note (`#28`), the non-invoice packing list (`#40`), and extracted Japan's 12-digit malformed T-Number (`#34`, `T800000000001`) verbatim without hallucinating an extra digit.

---

## Full Transparency: The Only 3 Imperfections Out of 40

We publish every miss alongside every win:

1. **`#19` (German Self-Billed Invoice `Gutschrift`, TypeCode `389`):** Flagged conservatively for review (`credit_note`) because the printed German header reads `GUTSCHRIFT`. Safe fail-closed hold; counted as 1 false alarm on valid bills.
2. **`#23` (French Factur-X Standard):** Verdict (`VERIFIED`) and all totals were 100% exact, but two line-item `unit_price` strings kept European comma notation (`"14,50"`) instead of dot decimal (`"14.50"`).
3. **`#34` (12-Digit Japan T-Number):** Extracted the exact 12-digit string verbatim (`diffs=[]`) and blocked cleanly by the deterministic audit gate (**0 / 40 Gated SFGR**), though the fast pre-gate pass did not flag the 12-vs-13 digit count on its own.

---

## Try Verify on 10 of Your Own Bills (Free, 48 Business Hours)

Benchmarks are a starting point—your own invoices are the real test. Send us **10 of your ugliest closed bills** (redacted or under NDA) and we will run Verify blind against your rules within 48 business hours.

**[Book a 30-minute call →](https://number7ai.com/48-hour-ugly-packet-test/)** · [Back to main benchmark hub](../README.md)

*Third-party benchmark corpus & strict evaluator by Luming Guo / [OneSmallIf Software LLC](https://github.com/onesmallif/invoice-ocr-sheets-benchmark-40) (MIT License).*
