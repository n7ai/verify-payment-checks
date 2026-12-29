# Aggregate Field Study: 130 Indian FMCG & Modern-Trade Shipments (Anonymized)

End-to-end automated audit of **130 real B2B & modern-trade shipments** (**172 raw files · 740 pages · 203 invoice cases**) across **14 Indian retail & e-commerce channels**.

*Privacy note: Strictly anonymized aggregate findings. No customer name, brand, depot, SKU, invoice number, raw document, or identifiable transaction value is published.*

## 1. Where the Dispute Value Actually Came From

| Root-cause bucket | Share of dispute value | Owner |
|---|---:|---|
| MRP / Price Mismatch | **30.3%** | Sales / Master Data |
| No PO / ASN / UPC Mismatch | **26.5%** | Sales / Master Data |
| Full Invoice Cancelled / RTO | **25.2%** | Buyer Inbound / Dispatch |
| Transit Damage | **11.1%** | Transporter / CFA |
| Short Supply / Unloading Gap | **5.6%** | Transporter / CFA |
| Partial Return (Other) | **1.4%** | Buyer / Ops Review |

**Headline finding:** **56.8%** of total dispute value occurred **before dispatch** (`30.3% + 26.5%`). Transit damage (`11.1%`) and short supply (`5.6%`) combined were under `17%`.

## 2. Why Only 31.5% Can Be Cleanly Auto-Closed

| Status across 203 invoice cases | Count | Share |
|---|---:|---:|
| Clean, unconditional **Received** | 64 | **31.5%** |
| SRN / dispute query not punched | 54 | **26.6%** |
| Needs human review (ambiguous stamps, missing pages, blank boxes) | 39 | **19.2%** |
| Gate-only stamp awaiting GRN | 20 | **9.9%** |
| Full Return to Origin (RTO) | 11 | **5.4%** |
| LR-only POD | 11 | **5.4%** |
| Pending GRN copy | 3 | **1.5%** |
| POD OK / GRN issue | 1 | **0.5%** |

## 3. Document Chaos & Legacy OCR Comparison

- **70.0% of packets (`91/130`)** contained rotated or upside-down scans (**58.6% / `434/740` pages**)
- **24.4% of raw files (`42/172`)** were exact duplicates across nested folders
- **16.2% of packets (`21/130`)** were fragmented multi-invoice LRs missing sibling invoices
- **18 packets** were mega-PDF bundles up to **30 pages / 9 invoices** per file
- **Legacy OCR smearing:** Single exceptions inside multi-invoice bundles were smeared across 8–9 unrelated invoices. Isolating each disputed line item to its exact invoice surfaced **5.6× more verified dispute value** with **0 crashes (`130/130`)** and **0 guessed rupee amounts**.

## Links
- Free zero-upload Invoice PDF Splitter (browser-local, auto OCR): https://number7ai.com/tools/mixed-invoice-pdf-splitter/
- Free 10-case check (48 business hours, NDA available): https://number7ai.com/48-hour-ugly-packet-test/
- Full 30-case public benchmark: https://n7ai.github.io/verify-payment-checks/
