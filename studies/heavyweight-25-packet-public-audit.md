# Heavyweight 25-Packet Public FOIA & Construction Change-Order Audit (758 Pages)

Most invoice-AI demos run on clean, single-page PDFs. Real enterprise accounts payable and construction billing arrive as **10-to-59-page binders** containing mixed invoices, change-order schedules, redacted scans, rotated expenditure sheets, and raw email dumps.

To test **Verify by Number7 AI** on heavyweight multi-page documents with **zero private customer data**, we downloaded **25 real public-sector FOIA binders and construction change orders (758 total pages, 10–59 pages per PDF)** permanently hosted on the Internet Archive and ran them through Verify's unified two-engine router (`<= 24 pages` via Verify Single-Doc `auto`; `> 24 pages` via Verify Full Multi-Pass Engine `auto`).

- **Interactive Visual Report (with cropped `#page=N` proofs):** [heavy-25.html](https://n7ai.github.io/verify-payment-checks/heavy-25.html)
- **Full Research Article:** [number7ai.com/research/heavyweight-25-packet-758-page-foia-audit/](https://number7ai.com/research/heavyweight-25-packet-758-page-foia-audit/)
- **Clean Machine-Readable Summary JSON:** [heavy-25-summary.json](../heavy-25-summary.json)

---

## Headline Numbers (100% Verified)

| Metric | Result |
|:---|---:|
| **Public PDFs audited** | **25 binders** (10–59 pages each) |
| **Total pages audited** | **758 pages** |
| **Auto-split document groups** | **110 groups** (16 multi-pass · 9 single-doc) |
| **Processing crashes** | **0 / 25** (including FOIA redactions & raw `.msg` binary dumps) |
| **Verdict distribution** | `11 PASS` · `4 MISMATCH` · `5 NEEDS_HUMAN` · `4 MISSING_PAGE` · `1 UNKNOWN` (corrupted Exchange binary dump `H22`) |

---

## Top Visually Verified Real-World Catches (Permanent `archive.org` Links)

Every featured finding below was opened on the source PDF page and confirmed by eye:

1. **Stanly County, NC — NCIC Invoices (`H10`, 35p, 11 groups — `MISMATCH`):**
   - Confirmed **$4,755.58 duplicate government check payment** for `Invoice #0011819-IN`, paid twice 30 days apart: `Check #5019` (`Rcpt #299679`, `10/15/2018`, p.22) and `Check #5044` (`Rcpt #307697`, `11/14/2018`, p.20).
   - Also flagged 1 unsigned approval slip (p.6) and 3 checks (`$6,583.04`, `$4,012.43`, `$3,773.40`) disbursed with missing supporting invoices.
   - Source: https://archive.org/details/6183537-NCIC-Invoices
2. **Sound Transit / King County Metro — Change Order No. 26 (`H01`, 52p — `MISMATCH`):**
   - Signed Price Schedule on **Page 23** leaves **$940,467 unallocated** inside Item A (`$1,917,654` fixed price vs. `$542,707` Regional + `$434,480` Agency-specific = `$977,187`), mislabels `A + B` (`$2,474,156`) as `TOTAL (B)`, and prints `GRAND TOTAL (A + B): $13,659,691` (`+$11,185,535` above `A + B`).
   - Source: https://archive.org/details/6445924-26-Change-Order-No-26-CCA-3-pdf
3. **Victoria County, TX — Virtus Group Hurricane Restoration (`H06`, 20p — `MISMATCH`):**
   - **Page 17** (`Invoice #18530123`, stamped `PAID AUG 13 2018`) computes `$9,377.07 - $6,759.74 = $2,617.33`, yet prints and pays **$2,617.74** (`+$0.41` arithmetic error stamped PAID).
   - Source: https://archive.org/details/6218740-08-13-2018-Vitrus-Invoice-From-County-Treasurer
4. **Victoria County, TX — Virtus Group (`H07`, 18p — `PASS` with note):**
   - **Page 15** (`Invoice #3450`, stamped `PAID MAR 5 2018`) prints a narrative transposition typo (`$34,434 × 2 = $68,868` vs. `$68,686` total). Because the billed line and total matched `$68,686.00`, Verify cleared `PASS` with a low-severity note instead of raising a false alarm.
   - Source: https://archive.org/details/6218741-03-05-2018-Vitrus-Invoice-From-County-Treasurer
5. **Life Resources of Georgia — Grant Invoice (`H08`, 25p — `NEEDS_HUMAN`):**
   - **$191,506.49 (94.6% of `$202,509.29`)** claimed under Category I Provider Costs with zero supporting provider invoices, plus an unsigned cover invoice (p.2) and an unshipped Amazon order (`Not Yet Shipped`, p.11).
   - Source: https://archive.org/details/6157986-LRG-Jan-18-Grant-Invoice
6. **Public Legal Billing Binder (`H13`, 59p, 19 groups — `MISSING_PAGE`):**
   - Caught missing `Page 4 of 4` of `Invoice #198117` (p.16), a court-reporter vendor mismatch (`Lance Randal, Inc.` p.4 vs. `United Reporting, Inc.` p.5), and a 1-in-47 line rate variance (`$208.60/hr` vs. `$212.80/hr`, p.14) — while verifying cleanly around black FOIA redactions.
   - Source: https://archive.org/details/5686969-Invoice-From-7-25-17-to-12-7-18
7. **Sound Transit — Change Order No. 12 (`H18`, 36p — `NEEDS_HUMAN`):**
   - Flagged an expired price quote (`4-Sep-2005`, 87 days before `11/30/05` execution, p.32), a `$1` modularized CST sum variance (`$9,358` vs. `$9,357`, p.32), and a missing year on King County's signature date (`7/2`, p.6).
   - Source: https://archive.org/details/6446124-12-Change-Order-No-12-pdf
8. **Family Values Resource Institute (`H19`, 32p — `MISMATCH`):**
   - Survived a corrupted raw Outlook `.msg` OLE/MAPI binary dump, extracted the UTF-16LE email body (pp.11–16), and flagged a **$4,000.00 duplicate Auditor reimbursement** (`$27,051.21` → `$23,051.21`).
   - Source: https://archive.org/details/5975932-RE-2000172305-Family-Values-Resource-Institute

---

## Clean Heavyweight Reconciliations (Zero False Alarms)

- **`H14` (52p, Mesa Vista Invoices):** Auto-split into **22 individual invoices**, **22/22 `PASS`** ([archive.org](https://archive.org/details/6243233-Mesa-Vista-Invoices-2016)).
- **`H09` (41p, Watauga County Detention Center GL):** Reconciled 16 GL account totals to the exact penny (**`$2,603,662.21` `PASS`**) ([archive.org](https://archive.org/details/6206308-Detention-center-invoices)).
- **`H03` (29p, Sound Transit CO #32):** Reconciled `$178,599` Attachment A + `$19,000` travel cap (**`PASS`**) ([archive.org](https://archive.org/details/6446022-32-Change-Order-No-32-pdf)).
- **`H05` (14p, ICAF / DHS-ICE Transportation Invoice):** Reconciled **`$311,279.89`** + 52,565 mileage logs (**`PASS`**) ([archive.org](https://archive.org/details/6426990-ICAF-Transportation-Invoice-June-2018)).

---

## Test Verify Blind on 10 of Your Own Multi-Page Packets

Send up to **10 closed multi-page bills, freight packets, or change orders** (redacted or under NDA) and get a page-cited discrepancy sheet within 48 business hours.

**[Book a free 10-bill check →](https://number7ai.com/48-hour-ugly-packet-test/?utm_source=verify-heavy-25&utm_medium=referral)** · [Back to main benchmark hub](../README.md)
