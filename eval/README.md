# Foundation-Model Baseline Evaluation

Reproducible evaluation harness for the 24 scored payment-check cases (**V07–V30**) in [Verify Payment Checks](../README.md) and on Hugging Face at [`Number7AI/verify-payment-checks`](https://huggingface.co/datasets/Number7AI/verify-payment-checks).

This harness is designed to answer one practical question for engineering and finance teams:

> **How do general-purpose foundation models and standard OCR pipelines perform on messy B2B payment packets using one standardized prompt?**

## Policy (No Overfit / No Vendor Gaming)

To keep results meaningful and reproducible:

- **Accepted submissions:** General-purpose foundation models (e.g. GPT, Claude, Gemini, Qwen-VL, Llama) or standard off-the-shelf OCR + LLM baselines run with the **single standardized prompt in [`prompt.txt`](prompt.txt)**.
- **Not accepted:** Custom-tuned commercial AP wrappers, per-case hardcoded logic, or prompts engineered specifically for V07–V30.
- **Public vs. private:** Only the 24 public cases live here. Real customer evaluations and held-out sets stay offline and are never published.

## Baseline Results

All scores below are published runs from [`../evidence.md`](../evidence.md). Machine-readable copy: [`leaderboard.csv`](leaderboard.csv).

| System | Input modality | Finished | Issues cleared in error | Correct bills cleared | Clear-or-Hold | Exact 3-class |
|:---|:---|---:|---:|---:|---:|---:|
| Verify Latest v2 *(reference engine)* | PDFs (71 pages) | 24/24 | 0/19 | 4/5 | **23/24 (95.8%)** | **18/24 (75.0%)** |
| Verify Earlier v2 | PDFs (71 pages) | 24/24 | 0/19 | 2/5 | 21/24 (87.5%) | 16/24 (66.7%) |
| Verify Original | PDFs (71 pages) | 23/24 | 0/19 | 2/5 | 21/24 (87.5%) | 17/24 (70.8%) |

*Want to add a general-purpose foundation-model baseline (e.g., GPT, Claude, Gemini, Qwen-VL)? Run the prompt below and open a PR updating `leaderboard.csv` with your exact model version, date, and `modality` (`text-summary` or `pdf`).*

## Quick Start

1. **Choose your input track (keep them separate in `leaderboard.csv`):**
   - `text-summary`: Use [`../practice.csv`](../practice.csv) (or [`Number7AI/verify-payment-checks`](https://huggingface.co/datasets/Number7AI/verify-payment-checks) on Hugging Face, CC BY 4.0).
   - `pdf`: Use the case PDFs in [`../documents/`](../documents/) (`V07.pdf`–`V30.pdf`) to test layout, page order, and duplicate scans.
2. **Send each case with [`prompt.txt`](prompt.txt)** and save outputs as JSONL (one line per case):

   ```json
   {"case": "V07", "action": "Request a fix", "reason": "Parts are $60 high and service is $60 low."}
   {"case": "V08", "action": "Request a fix", "reason": "All 90 accepted units qualify for $14."}
   ```

   Valid `action` values: `Clear`, `Request a fix`, `Review`.
3. **Score locally** (zero dependencies, Python 3.9+):

   ```bash
   python eval/score.py path/to/predictions.jsonl --verbose
   ```

   For machine-readable output:

   ```bash
   python eval/score.py path/to/predictions.jsonl --format json
   ```

## License Note

Only the V07–V30 text tables (`practice.csv` and `expected.csv`) are licensed under CC BY 4.0 — see [`../DATA-LICENSE.md`](../DATA-LICENSE.md). Source PDFs in `documents/` are excluded from CC BY 4.0 and remain available here for evaluation only.
