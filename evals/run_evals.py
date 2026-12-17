#!/usr/bin/env python3
"""
Automated CI Evaluation Runner for awesome-agent-magicbox.
Tests skills/agent-magicbox/scripts/route.py against evals/routing_eval.json
to guarantee zero-keyword symptom recall, companion co-retrieval, decision-tree
surfacing, official-only provenance filtering, and avoid_fallback guardrails.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "agent-magicbox" / "scripts"))
import route as router  # noqa: E402

EVAL_PATH = ROOT / "evals" / "routing_eval.json"
REPORT_PATH = ROOT / "evals" / "latest_report.json"


def run_suite() -> tuple[int, int, list[dict[str, Any]]]:
    suite = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
    cases = suite.get("cases", [])
    passed = 0
    results: list[dict[str, Any]] = []

    for case in cases:
        cid = case["id"]
        query = case["query"]
        top_k = case.get("top", 5)
        official_only = bool(case.get("official_only", False))

        out = router.route(query, top_k=top_k, prefer_official=official_only)
        rec_tools = out["recommended_tools"]
        rec_ids = [t["id"] for t in rec_tools]
        comp_ids = [c["companion"] for c in out["companion_injections"]]
        trees = out["disambiguation_trees"]

        errors: list[str] = []

        if "must_include_any" in case:
            expected_any = set(case["must_include_any"])
            if not (expected_any & set(rec_ids)):
                errors.append(f"Expected any of {sorted(expected_any)}, got {rec_ids}")

        if "must_include_all" in case:
            missing = [x for x in case["must_include_all"] if x not in rec_ids]
            if missing:
                errors.append(f"Missing required tool(s) {missing} in {rec_ids}")

        if "expect_companion" in case:
            comp = case["expect_companion"]
            if comp not in comp_ids and comp not in rec_ids:
                errors.append(f"Expected companion '{comp}' co-retrieved, got companions={comp_ids}, rec={rec_ids}")

        if case.get("expect_decision_tree") and not trees:
            errors.append("Expected at least one disambiguation decision tree, got none")

        if case.get("forbid_community"):
            bad = [t["id"] for t in rec_tools if t.get("origin") != "official"]
            if bad:
                errors.append(f"Official-only violation: returned community tool(s) {bad}")

        if case.get("expect_avoid_fallback"):
            if not rec_tools or any(not t.get("avoid_fallback") for t in rec_tools):
                errors.append("Missing avoid_fallback guardrail on recommended tool(s)")

        ok = len(errors) == 0
        if ok:
            passed += 1
        results.append({
            "id": cid,
            "category": case.get("category", ""),
            "passed": ok,
            "recommended": rec_ids,
            "companions": comp_ids,
            "decision_trees": len(trees),
            "errors": errors,
        })

    return passed, len(cases), results


def main() -> int:
    passed, total, results = run_suite()
    rate = round((passed / total) * 100.0, 1) if total else 0.0
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    report = {
        "generated_at": now,
        "passed": passed,
        "total": total,
        "pass_rate": rate,
        "results": results,
    }
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"=== Agent Magicbox Zero-Keyword Routing Eval ({passed}/{total} = {rate}%) ===")
    for r in results:
        mark = "PASS" if r["passed"] else "FAIL"
        print(f"  [{mark}] {r['id']:38s} -> {r['recommended']} (companions={r['companions']}, trees={r['decision_trees']})")
        for err in r["errors"]:
            print(f"         ! {err}")

    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
