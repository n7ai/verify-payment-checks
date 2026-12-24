[← All payment checks](../README.md) · [Test results](../README.md#how-did-verify-do)

# Delivery

Choose a case. Check the pages and decide whether to clear the bill, ask a question or request a correction.

- [Three boxes went back](https://n7ai.github.io/verify-payment-checks/#V02) — Should collections dispute a shortage of three boxes?
- [Cartons versus pieces](https://n7ai.github.io/verify-payment-checks/#V11) — Do 228 accepted pieces and one returned carton account for all 240 pieces?
- [Two invoices in a shuffled scan](https://n7ai.github.io/verify-payment-checks/#V12) — Which invoice has the shortage?
- [A return awaiting inspection](https://n7ai.github.io/verify-payment-checks/#V13) — Is the return value final?
- [The receipt arrived later](https://n7ai.github.io/verify-payment-checks/#V14) — Can a later receipt close the missing proof?
- [Two copies of one receipt](https://n7ai.github.io/verify-payment-checks/#V15) — Did the buyer accept 80 units?

## V02 · Three boxes went back

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V02) · [Download PDF](../documents/V02.pdf)

<details>
<summary>View all 3 pages</summary>

![V02 page 1](../documents/V02-0.webp)

![V02 page 2](../documents/V02-1.webp)

![V02 page 3](../documents/V02-2.webp)

</details>

Should collections dispute a shortage of three boxes?

- **Bill · p. 1** — 85 boxes billed for ₹4,04,268.
- **Receiving note · p. 1** — 82 accepted. Three boxes of oil leaked.
- **Transport receipt · p. 2** — The driver took three boxes back.

<details>
<summary>Compare your answer</summary>

**Worked example**

**Review** · The two records agree on 82 accepted. If the buyer recorded 82, there is no shortage to dispute. The return is worth ₹12,744 including tax.

Check whether the supplier issued the credit before adjusting the balance.

</details>

## V11 · Cartons versus pieces

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V11) · [Download PDF](../documents/V11.pdf)

<details>
<summary>View all 3 pages</summary>

![V11 page 1](../documents/V11-0.webp)

![V11 page 2](../documents/V11-1.webp)

![V11 page 3](../documents/V11-2.webp)

</details>

Do 228 accepted pieces and one returned carton account for all 240 pieces?

- **Order** — 20 cartons, 12 pieces each.
- **Receipt** — 228 accepted pieces.
- **Returns** — One carton rejected as damaged.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Clear** · 228 pieces are 19 cartons. One returned carton explains the other 12 pieces.

Match the quantity and check the return credit separately.

**Verify v2 · Asked for review** — The 228 accepted pieces and 12 returned pieces account for all 240. Verify still asked for the signed return slip.

</details>

## V12 · Two invoices in a shuffled scan

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V12) · [Download PDF](../documents/V12.pdf)

<details>
<summary>View all 4 pages</summary>

![V12 page 1](../documents/V12-0.webp)

![V12 page 2](../documents/V12-1.webp)

![V12 page 3](../documents/V12-2.webp)

![V12 page 4](../documents/V12-3.webp)

</details>

Which invoice has the shortage?

- **Page 1** — Receipt B shows 44 units. Receipt A on page 4 shows 30.
- **Page 2** — Invoice A lists 30 units.
- **Page 3** — Invoice B lists 50 units.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Request a fix** · Invoice A matches its own receipt. Invoice B is six units above delivery. Page order would pair the wrong records.

Ask about six units on B only.

**✓ Verify v2 matched this decision.**

</details>

## V13 · A return awaiting inspection

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V13) · [Download PDF](../documents/V13.pdf)

<details>
<summary>View all 3 pages</summary>

![V13 page 1](../documents/V13-0.webp)

![V13 page 2](../documents/V13-1.webp)

![V13 page 3](../documents/V13-2.webp)

</details>

Is the return value final?

- **Return request** — 18 units claimed.
- **Warehouse** — 18 units collected for inspection.
- **Inspection** — Outcome blank. Credit depends on accepted defects.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Review** · Pickup does not establish the number eligible for credit.

Ask the quality team for the settled quantity.

**✓ Verify v2 matched this decision.**

</details>

## V14 · The receipt arrived later

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V14) · [Download PDF](../documents/V14.pdf)

<details>
<summary>View all 3 pages</summary>

![V14 page 1](../documents/V14-0.webp)

![V14 page 2](../documents/V14-1.webp)

![V14 page 3](../documents/V14-2.webp)

</details>

Can a later receipt close the missing proof?

- **Monday** — Bill A lists 32 units. Receipt missing.
- **Friday** — Buyer receipt identifies bill A and confirms 32 units.
- **Order** — Same buyer, location and item.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Clear** · The later receipt resolves this delivery question. It belongs to the original bill.

Attach the receipt to A and avoid creating a second bill.

**✓ Verify v2 matched this decision.**

</details>

## V15 · Two copies of one receipt

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V15) · [Download PDF](../documents/V15.pdf)

<details>
<summary>View all 3 pages</summary>

![V15 page 1](../documents/V15-0.webp)

![V15 page 2](../documents/V15-1.webp)

![V15 page 3](../documents/V15-2.webp)

</details>

Did the buyer accept 80 units?

- **Invoice** — 80 units at ₹100 each.
- **First scan** — Receipt 17 for 40 units.
- **Second scan** — The same receipt 17 appears again, rotated.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Review** · Only 40 distinct units are evidenced. The second scan adds no new receipt.

Request the second delivery record before settling the other 40.

**Verify v2 · Flagged an error** — Verify counted one receipt for 40 units and flagged the other 40 as an error. A second receipt could resolve the question.

</details>

[Try up to ten of your bills free](https://number7ai.com/48-hour-ugly-packet-test/) · Start with a 30-minute call.
