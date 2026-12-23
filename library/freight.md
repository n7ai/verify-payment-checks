[← All payment checks](../README.md) · [Test results](../README.md#how-did-verify-do)

# Freight

Choose a case. Check the pages and decide whether to clear the bill, ask a question or request a correction.

- [The missing freight rate](https://n7ai.github.io/verify-payment-checks/#V03) — What amount should the carrier pay for lost weight?
- [Free days at the port](https://n7ai.github.io/verify-payment-checks/#V16) — Are two days of charges justified?
- [Freight already included](https://n7ai.github.io/verify-payment-checks/#V17) — Can the carrier charge for every carton?
- [Loss inside the allowance](https://n7ai.github.io/verify-payment-checks/#V18) — Should the buyer deduct anything?
- [Faded weight slip](https://n7ai.github.io/verify-payment-checks/#V19) — Can you tie the slip to this bill?

## V03 · The missing freight rate

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V03) · [Download PDF](../documents/V03.pdf)

<details>
<summary>View all 3 pages</summary>

![V03 page 1](../documents/V03-0.webp)

![V03 page 2](../documents/V03-1.webp)

![V03 page 3](../documents/V03-2.webp)

</details>

What amount should the carrier pay for lost weight?

- **Dispatch · p. 1** — Loaded truck 42,860 kg. Empty truck 14,220 kg.
- **Arrival · p. 2** — The goods arrived 940 kg lighter.
- **Terms · p. 3** — Loss allowance 0.5%. No rate per kg.

<details>
<summary>Compare your answer</summary>

**Worked example**

**Review** · The load weighed 28,640 kg. The allowance covers 143.2 kg, leaving 796.8 kg over the limit. A weight difference alone cannot price the claim.

Confirm the rate and whether it applies to all loss or only the excess.

</details>

## V16 · Free days at the port

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V16) · [Download PDF](../documents/V16.pdf)

<details>
<summary>View all 3 pages</summary>

![V16 page 1](../documents/V16-0.webp)

![V16 page 2](../documents/V16-1.webp)

![V16 page 3](../documents/V16-2.webp)

</details>

Are two days of charges justified?

- **Container record** — Nine days in use.
- **Contract** — Seven days free. $60 per additional day.
- **Invoice** — Two days billed at $60 each.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Clear** · Nine less seven leaves two chargeable days. The $120 bill matches.

Keep the gate dates with the approved charge.

**Verify v2 · Cleared** — Nine days in use, less seven free days, leaves two days at $60 each. The $120 charge matches.

</details>

## V17 · Freight already included

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V17) · [Download PDF](../documents/V17.pdf)

<details>
<summary>View all 3 pages</summary>

![V17 page 1](../documents/V17-0.webp)

![V17 page 2](../documents/V17-1.webp)

![V17 page 3](../documents/V17-2.webp)

</details>

Can the carrier charge for every carton?

- **Rate card** — First 100 cartons included. $3 each above 100.
- **Dispatch** — 125 cartons shipped.
- **Invoice** — Additional freight $375.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Request a fix** · Only 25 cartons attract the extra rate. That costs $75.

Ask the carrier to remove $300.

**✓ Verify v2 matched this decision.**

</details>

## V18 · Loss inside the allowance

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V18) · [Download PDF](../documents/V18.pdf)

<details>
<summary>View all 3 pages</summary>

![V18 page 1](../documents/V18-0.webp)

![V18 page 2](../documents/V18-1.webp)

![V18 page 3](../documents/V18-2.webp)

</details>

Should the buyer deduct anything?

- **Dispatch** — 20,000 kg.
- **Arrival** — 19,940 kg.
- **Contract** — No deduction up to 0.4% of dispatch weight.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Clear** · A 60 kg loss is inside the 80 kg allowance.

Leave the freight payment unchanged for this check.

**✓ Verify v2 matched this decision.**

</details>

## V19 · Faded weight slip

[View in the demo](https://n7ai.github.io/verify-payment-checks/#V19) · [Download PDF](../documents/V19.pdf)

<details>
<summary>View all 3 pages</summary>

![V19 page 1](../documents/V19-0.webp)

![V19 page 2](../documents/V19-1.webp)

![V19 page 3](../documents/V19-2.webp)

</details>

Can you tie the slip to this bill?

- **Bill** — Truck 41 delivered steel.
- **Weight slip** — Net weight readable. Vehicle and invoice references faded.
- **Gate book** — Two trucks delivered steel that day.

<details>
<summary>Compare your answer</summary>

**Expected decision**

**Review** · The weight might be correct but it could belong to either truck.

Request a legible ticket or a gate reference that links it to the bill.

**✓ Verify v2 matched this decision.**

</details>

[Try up to ten of your bills free](https://number7ai.com/48-hour-ugly-packet-test/) · Start with a 30-minute call.
