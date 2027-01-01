# Score the payment decisions

Start with the [public questions](../practice.csv) or the [case PDFs](../documents/). Keep results from summaries separate from results on full documents. Compare your answers with the [answer key](../expected.csv) after you finish.

Save your decisions as JSONL, one per case.

```json
{"case": "V07", "action": "Request a fix", "reason": "Parts are $60 high and service is $60 low."}
{"case": "V08", "action": "Request a fix", "reason": "All 90 accepted units qualify for $14."}
```

Valid `action` values: `Clear`, `Request a fix`, `Review`.
Run the scorer from the repository root with Python 3.9 or newer.

```bash
python eval/score.py path/to/predictions.jsonl --verbose
```

For multi-issue cases (`V07`, `V21`, `V27`), `eval/score.py` also checks `reason` (and optional `findings`) to verify that secondary traps were not missed — for example, flagging `V27` for the `$500` words-vs-figures mismatch while missing the silent bank-account change. Pass `--strict-findings` to fail with a non-zero exit code if any required finding is missing.

Count an incorrect clearance separately from a disagreement about why to hold a payment. [See the scoring notes](../evidence.md) and [reuse terms](../DATA-LICENSE.md).

## Compare the three runs

[Download the results](leaderboard.csv). Each run used the same 24 sample cases, including five that should clear. A timeout earns no credit. A request for a correction and a request for review both hold payment, but only the expected action earns an exact match. The instructions varied across runs.

The [20 public invoices](https://number7ai.com/research/raw-vlm-apis-vs-verify-public-foia/) use a separate scoring method. A flag is counted once per invoice. A missing answer counts as a failure, never as a correct clearance. Do not combine these figures with the 24 sample cases.
