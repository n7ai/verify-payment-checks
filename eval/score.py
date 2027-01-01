#!/usr/bin/env python3
"""Score predictions on the 24-case Verify Payment Checks benchmark (V07-V30).

Zero external dependencies (Python 3.9+ stdlib only).

Usage:
    python eval/score.py path/to/predictions.jsonl
    python eval/score.py path/to/predictions.jsonl --verbose
    python eval/score.py path/to/predictions.jsonl --format json

Each line of predictions.jsonl should be a JSON object:
    {"case": "V07", "action": "Request a fix", "reason": "..."}

CSV predictions with headers `Case,Action` (or `case,action`) are also accepted.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_EXPECTED = ROOT / "expected.csv"

VALID_ACTIONS = {
    "clear": "Clear",
    "request a fix": "Request a fix",
    "review": "Review",
}

# Multi-issue cases where label-only grading would grant full credit even if a
# model catches one issue and misses a critical secondary trap (e.g., V27's
# silent bank-account switch paired with a $500 words-vs-figures mismatch).
REQUIRED_FINDINGS: dict[str, list[tuple[str, re.Pattern[str]]]] = {
    "V07": [
        ("parts_overcharge", re.compile(r"\b(parts?|materials?|overcharg\w*|60\s*(high|over|more))\b", re.I)),
        ("service_undercharge", re.compile(r"\b(service|labou?r|undercharg\w*|offset\w*|net\s*(zero|0|no)|60\s*(low|under|less))\b", re.I)),
    ],
    "V21": [
        ("start_date_basis", re.compile(r"\b(start\w*|anchor\w*|trigger\w*|basis|invoice\s+date|ship\w*\s+date|deliver\w*\s+date|bl\s+date)\b", re.I)),
        ("period_length", re.compile(r"\b(periods?|days?|tenors?|durations?|lengths?|terms?)\b", re.I)),
    ],
    "V27": [
        ("amount_mismatch_500", re.compile(r"(500|\bwords?\b|\bfigures?\b|\bwritten\b|\bnumerals?\b|\btotals?\s+differ|\bmismatch\b|\bdiscrepanc\w*)", re.I)),
        ("bank_account_change", re.compile(r"\b(bank\w*|account\w*|beneficiar\w*|iban|swift|bic|routing|remit\w*|wire|payee|sort\s*code)\b", re.I)),
    ],
}


def check_required_findings(case_id: str, text: str) -> list[str]:
    """Return names of required findings missing from `text` for multi-issue cases."""
    checks = REQUIRED_FINDINGS.get(case_id)
    if not checks:
        return []
    return [name for name, pattern in checks if not pattern.search(text or "")]


def normalize_action(raw: str | None) -> str | None:
    if not raw:
        return None
    cleaned = " ".join(str(raw).strip().lower().split())
    return VALID_ACTIONS.get(cleaned)


def to_binary(action: str | None) -> str | None:
    if action is None:
        return None
    return "Clear" if action == "Clear" else "Hold"


def load_expected(path: Path) -> dict[str, dict[str, str]]:
    expected: dict[str, dict[str, str]] = {}
    with path.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            case_id = row["Case"].strip().upper()
            action = normalize_action(row["Expected action"])
            if not action:
                raise ValueError(f"Invalid expected action for {case_id}: {row['Expected action']!r}")
            expected[case_id] = {
                "action": action,
                "reason": row.get("Reason", "").strip(),
            }
    return expected


def load_predictions(path: Path) -> dict[str, dict[str, str | None]]:
    preds: dict[str, dict[str, str | None]] = {}
    if path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                norm = {k.strip().lower(): v for k, v in row.items() if k is not None}
                case_id = (norm.get("case") or "").strip().upper()
                if not case_id:
                    continue
                action_raw = (
                    norm.get("action")
                    or norm.get("predicted action")
                    or norm.get("decision")
                    or norm.get("expected action")
                )
                preds[case_id] = {
                    "action": normalize_action(action_raw),
                    "reason": (norm.get("reason") or "").strip(),
                }
        return preds

    with path.open(encoding="utf-8-sig") as f:
        for line_no, line in enumerate(f, start=1):
            text = line.strip()
            if not text:
                continue
            try:
                obj = json.loads(text)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_no} of {path}: {exc}") from exc
            case_id = str(obj.get("case") or obj.get("Case") or "").strip().upper()
            if not case_id:
                raise ValueError(f"Missing 'case' field on line {line_no} of {path}")
            action_raw = obj.get("action") or obj.get("Action") or obj.get("decision")
            reason_parts: list[str] = []
            if obj.get("reason"):
                reason_parts.append(str(obj["reason"]).strip())
            findings_raw = obj.get("findings")
            if isinstance(findings_raw, list):
                for item in findings_raw:
                    reason_parts.append(json.dumps(item, ensure_ascii=False) if isinstance(item, dict) else str(item))
            elif isinstance(findings_raw, str) and findings_raw.strip():
                reason_parts.append(findings_raw.strip())
            preds[case_id] = {
                "action": normalize_action(action_raw),
                "reason": " | ".join(p for p in reason_parts if p),
            }
    return preds


def score(expected: dict[str, dict[str, str]], preds: dict[str, dict[str, str | None]]) -> dict:
    total = len(expected)
    finished = 0
    exact = 0
    strict_exact = 0
    binary_match = 0
    should_hold = 0
    false_clears = 0
    should_clear = 0
    true_clears = 0
    multi_issue_total = 0
    multi_issue_passed = 0
    details = []

    for case_id in sorted(expected):
        exp_action = expected[case_id]["action"]
        exp_bin = to_binary(exp_action)
        pred_entry = preds.get(case_id)
        pred_action = pred_entry["action"] if pred_entry else None
        pred_reason = (pred_entry.get("reason") or "") if pred_entry else ""
        pred_bin = to_binary(pred_action)

        if pred_action is not None:
            finished += 1

        is_exact = pred_action == exp_action
        is_binary = pred_bin == exp_bin
        missed_findings = check_required_findings(case_id, pred_reason)
        is_multi_issue = case_id in REQUIRED_FINDINGS

        if is_multi_issue:
            multi_issue_total += 1
            if is_binary and not missed_findings:
                multi_issue_passed += 1

        is_strict_exact = is_exact and not missed_findings

        if is_exact:
            exact += 1
        if is_strict_exact:
            strict_exact += 1
        if is_binary:
            binary_match += 1

        if exp_bin == "Hold":
            should_hold += 1
            if pred_bin == "Clear":
                false_clears += 1
        else:
            should_clear += 1
            if pred_bin == "Clear":
                true_clears += 1

        details.append(
            {
                "case": case_id,
                "expected": exp_action,
                "predicted": pred_action or "MISSING",
                "binary_match": is_binary,
                "exact_match": is_exact,
                "strict_exact_match": is_strict_exact,
                "missed_findings": missed_findings,
            }
        )

    return {
        "total": total,
        "finished": finished,
        "false_clears": false_clears,
        "should_hold": should_hold,
        "true_clears": true_clears,
        "should_clear": should_clear,
        "binary_match": binary_match,
        "binary_pct": round((binary_match / total) * 100, 1) if total else 0.0,
        "exact_match": exact,
        "exact_pct": round((exact / total) * 100, 1) if total else 0.0,
        "multi_issue_total": multi_issue_total,
        "multi_issue_passed": multi_issue_passed,
        "strict_exact_match": strict_exact,
        "strict_exact_pct": round((strict_exact / total) * 100, 1) if total else 0.0,
        "details": details,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Score Verify Payment Checks predictions (V07-V30).")
    parser.add_argument("predictions", type=Path, help="Path to predictions (.jsonl or .csv)")
    parser.add_argument("--expected", type=Path, default=DEFAULT_EXPECTED, help="Path to expected.csv")
    parser.add_argument("--verbose", action="store_true", help="Print per-case comparison table")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="Output format")
    parser.add_argument(
        "--strict-findings",
        action="store_true",
        help="Exit non-zero if any multi-issue case misses a required finding in its reason/findings",
    )
    args = parser.parse_args()

    expected = load_expected(args.expected)
    preds = load_predictions(args.predictions)
    result = score(expected, preds)

    if args.format == "json":
        print(json.dumps(result, indent=2))
        if args.strict_findings and result["multi_issue_passed"] < result["multi_issue_total"]:
            return 1
        return 0

    print("Verify Payment Checks (V07-V30) — Evaluation Summary")
    print("=" * 56)
    print(f"Finished with valid decision : {result['finished']}/{result['total']}")
    print(f"Issues cleared in error      : {result['false_clears']}/{result['should_hold']}")
    print(f"Correct bills cleared        : {result['true_clears']}/{result['should_clear']}")
    print(f"Clear-or-Hold match          : {result['binary_match']}/{result['total']} ({result['binary_pct']}%)")
    print(f"Exact 3-class match (label)  : {result['exact_match']}/{result['total']} ({result['exact_pct']}%)")
    if result["multi_issue_total"]:
        print(
            f"Multi-issue findings check   : {result['multi_issue_passed']}/{result['multi_issue_total']}"
            f" (Strict exact: {result['strict_exact_match']}/{result['total']}, {result['strict_exact_pct']}%)"
        )
        missed_rows = [r for r in result["details"] if r["missed_findings"]]
        if missed_rows:
            print("Missed required findings     :")
            for r in missed_rows:
                print(f"  - {r['case']}: {', '.join(r['missed_findings'])}")

    if args.verbose:
        print()
        print(f"{'Case':<6} {'Expected':<15} {'Predicted':<15} {'Bin':<5} {'Exact':<6} {'Findings'}")
        print("-" * 64)
        for row in result["details"]:
            bin_mark = "OK" if row["binary_match"] else "ERR"
            exact_mark = "OK" if row["exact_match"] else "-"
            find_mark = f"MISS({','.join(row['missed_findings'])})" if row["missed_findings"] else "OK"
            print(f"{row['case']:<6} {row['expected']:<15} {row['predicted']:<15} {bin_mark:<5} {exact_mark:<6} {find_mark}")

    if args.strict_findings and result["multi_issue_passed"] < result["multi_issue_total"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
