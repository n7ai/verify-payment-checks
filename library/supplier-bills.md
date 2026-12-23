[← All payment checks](../README.md) · [Test results](../README.md#how-did-verify-do)

# Supplier bills

Choose a case. Check the pages and decide whether to clear the bill, ask a question or request a correction.

- [The signed job](https://n7ai.github.io/verify-payment-checks/#V01) — The buyer signed off on the work. Would you release the full payment?
- [A price missing from the order](https://n7ai.github.io/verify-payment-checks/#V05) — Would you challenge a unit price of $50.80?
- [A new rate on old deliveries](https://n7ai.github.io/verify-payment-checks/#V06) — Does the later invoice date justify $52 for every unit?
- [Two wrong lines, one right total](https://n7ai.github.io/verify-payment-checks/#V07) — Can the team accept a matching total?
- [A discount on every unit](https://n7ai.github.io/verify-payment-checks/#V08) — Which items qualify for the lower price?
- [The credit already applied](https://n7ai.github.io/verify-payment-checks/#V09) — How much of this order is left to bill?
- [Tax before the discount](https://n7ai.github.io/verify-payment-checks/#V10) — Is the tax based on the agreed amount?

## V01 · The signed job

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V01) · [Download PDF](../documents/V01.pdf)

<details>
<summary>View all 3 pages</summary>

![V01 page 1](../documents/V01-0.webp)

![V01 page 2](../documents/V01-1.webp)

![V01 page 3](../documents/V01-2.webp)

</details>

The buyer signed off on the work. Would you release the full payment?

- **Invoice · p. 1** — ₹10,05,360 including 18% tax. Subtotal ₹8,52,000. Lines add up to ₹8,37,000.
- **Order · p. 2** — Setup approved at ₹60,000. The bill lists ₹75,000.
- **Certificate · p. 3** — Work completed and signed off.

<details>
<summary>Compare your answer</summary>

**Worked example**

**Request a fix** · The subtotal is ₹15,000 too high. Setup adds a separate ₹15,000 error. With tax the bill is ₹35,400 too high.

Ask for a corrected bill of ₹9,69,960.

</details>

## V05 · A price missing from the order

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V05) · [Download PDF](../documents/V05.pdf)

<details>
<summary>View all 3 pages</summary>

![V05 page 1](../documents/V05-0.webp)

![V05 page 2](../documents/V05-1.webp)

![V05 page 3](../documents/V05-2.webp)

</details>

Would you challenge a unit price of $50.80?

- **Order** — $50 before 7 December. $52 from 7 December. Use the delivery date.
- **Receipt** — 60 arrived before the change and 40 after.
- **Invoice** — 100 bearings at $50.80.

<details>
<summary>Compare your answer</summary>

**Worked example**

**Clear** · 60 × $50 plus 40 × $52 gives $5,080. The blended price is right even though it never appears on the order.

Leave the line unchanged and keep both receipts.

</details>

## V06 · A new rate on old deliveries

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V06) · [Download PDF](../documents/V06.pdf)

<details>
<summary>View all 3 pages</summary>

![V06 page 1](../documents/V06-0.webp)

![V06 page 2](../documents/V06-1.webp)

![V06 page 3](../documents/V06-2.webp)

</details>

Does the later invoice date justify $52 for every unit?

- **Order** — Price rises from $50 to $52 on 7 December. Delivery date controls.
- **Receipt** — 60 arrived before the change and 40 after.
- **Invoice** — All 100 billed at $52. Tax is 8%.

<details>
<summary>Compare your answer</summary>

**Worked example**

**Request a fix** · The earlier 60 cost $2 less each. The $120 difference adds $9.60 of tax.

Ask for a $129.60 reduction to $6,566.40.

</details>

## V07 · Two wrong lines, one right total

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V07) · [Download PDF](../documents/V07.pdf)

<details>
<summary>View all 2 pages</summary>

![V07 page 1](../documents/V07-0.webp)

![V07 page 2](../documents/V07-1.webp)

</details>

Can the team accept a matching total?

- **Order** — Parts $480. Service $320.
- **Bill** — Parts $540. Service $260.
- **Total** — Both documents show $800 before tax.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Request a fix** · Parts are $60 high and service is $60 low. There is no net overcharge.

Correct both lines without claiming money back.

**✓ Verify v2 matched this decision.**

</details>

## V08 · A discount on every unit

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V08) · [Download PDF](../documents/V08.pdf)

<details>
<summary>View all 3 pages</summary>

![V08 page 1](../documents/V08-0.webp)

![V08 page 2](../documents/V08-1.webp)

![V08 page 3](../documents/V08-2.webp)

</details>

Which items qualify for the lower price?

- **Order** — At 80 units or more, all units cost $14. Otherwise $16.
- **Receipt** — 90 accepted.
- **Bill** — 80 at $16 plus 10 at $14.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Request a fix** · The order makes all 90 eligible. The bill is $1,420 instead of $1,260 before tax.

Request a $160 correction.

**✓ Verify v2 matched this decision.**

</details>

## V09 · The credit already applied

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V09) · [Download PDF](../documents/V09.pdf)

<details>
<summary>View all 3 pages</summary>

![V09 page 1](../documents/V09-0.webp)

![V09 page 2](../documents/V09-1.webp)

![V09 page 3](../documents/V09-2.webp)

</details>

How much of this order is left to bill?

- **Order** — $5,000 total.
- **History** — $2,000 billed earlier. A $300 credit reversed part of that bill.
- **Final bill** — $3,300 requested.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Clear** · Earlier net billing is $1,700. The last $3,300 brings the total to $5,000.

Keep the credit with the earlier bill so it is applied once.

**Verify v2 · Cleared** — The $300 credit reverses part of the earlier bill in this example. That leaves $1,700 already billed and $3,300 due. Confirm the reason for the credit before relying on that balance.

</details>

## V10 · Tax before the discount

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V10) · [Download PDF](../documents/V10.pdf)

<details>
<summary>View all 2 pages</summary>

![V10 page 1](../documents/V10-0.webp)

![V10 page 2](../documents/V10-1.webp)

</details>

Is the tax based on the agreed amount?

- **Terms** — Apply the 10% discount first. Then add 5% tax.
- **Order** — ₹80,000 before discount.
- **Invoice** — Discount ₹8,000. Tax ₹4,000.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Request a fix** · The discounted value is ₹72,000. Under these terms tax is ₹3,600.

Request a ₹400 reduction to ₹75,600.

**✓ Verify v2 matched this decision.**

</details>

[Try up to ten of your bills free](https://number7ai.com/48-hour-ugly-packet-test/) · Start with a 30-minute call.
