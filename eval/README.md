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

Count an incorrect clearance separately from a disagreement about why to hold a payment. [See the scoring notes](../evidence.md) and [reuse terms](../DATA-LICENSE.md).
