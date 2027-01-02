# Aggregate Field Study: ~130 Indian FMCG & Modern-Trade Shipments (Anonymized)

End-to-end automated audit of **~130 real B2B & modern-trade shipments** (**~740 pages · 200+ invoice cases**) across **10+ Indian retail & e-commerce channels**.

*Privacy note: Strictly anonymized, rounded aggregate findings. No customer name, brand, depot, SKU, invoice number, exact transaction ledger, or raw document is published.*

## 1. Where the Dispute Value Actually Came From

| Root-cause bucket | Approx. share of dispute value | Owner |
|---|---:|---|
| MRP / Price Mismatch | **~30%** | Sales / Master Data |
| No PO / ASN / UPC Mismatch | **~27%** | Sales / Master Data |
| Full Invoice Cancelled / RTO | **~25%** | Buyer Inbound / Dispatch |
| Transit Damage | **~11%** | Transporter / CFA |
| Short Supply / Unloading Gap | **~6%** | Transporter / CFA |
| Partial Return (Other) | **~1–2%** | Buyer / Ops Review |

**Headline finding:** **Over 55%** of total dispute value occurred **before dispatch** (`~30% + ~27%`). Transit damage (`~11%`) and short supply (`~6%`) combined were under `~17%`.

## 2. Why Only ~32% Can Be Cleanly Auto-Closed

| Status across 200+ invoice cases | Approx. share |
|---|---:|
| Clean, unconditional **Received** | **~32%** |
| SRN / dispute query not punched | **~27%** |
| Needs human review (ambiguous stamps, missing pages, blank boxes) | **~19%** |
| Gate-only stamp awaiting GRN | **~10%** |
| Full Return to Origin (RTO) | **~5%** |
| LR-only POD / missing GRN backup | **~7%** |

## 3. Document Chaos & Legacy OCR Comparison

- **~70% of packets (~60% of pages)** contained rotated or upside-down scans
- **~25% of raw uploads** were exact duplicate files across nested folders
- **~15%+ of packets** were fragmented multi-invoice LRs missing sibling invoices
- Multi-invoice mega-PDF bundles ran up to **~30 pages** per file
- **Legacy OCR smearing:** Single exceptions inside multi-invoice bundles were smeared across unrelated sibling invoices. Isolating each disputed line item to its exact invoice surfaced **>5× more verified dispute value (~₹7L+ vs. ~₹1.3L)** with **0 crashes** and **0 guessed rupee amounts**.

## Links
- Interactive visual teardown: https://n7ai.github.io/verify-payment-checks/fmcg-130.html
- Companion 130-case AI referral study: https://number7ai.com/research/130-packet-llm-vs-deterministic-benchmark/
- Free zero-upload Invoice PDF Splitter (browser-local, auto OCR): https://number7ai.com/tools/mixed-invoice-pdf-splitter/
- Free 10-case check (48 business hours, NDA available): https://number7ai.com/48-hour-ugly-packet-test/
- Full 30-case public benchmark: https://n7ai.github.io/verify-payment-checks/
