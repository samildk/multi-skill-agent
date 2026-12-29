import json
import os
import time
from pathlib import Path

from agent.router import build_router_llm, route

ROOT = Path(__file__).resolve().parent.parent
cases = json.loads((ROOT / "eval/cases.json").read_text(encoding="utf-8"))
router_llm = build_router_llm()

rows, detected, exact = [], 0, 0
for number, case in enumerate(cases, 1):
    decision = route(case["prompt"], router_llm)
    expected = case["skills"]
    got = [skill.value for skill in decision.skills]

    skills_ok = set(got) == set(expected) and decision.needs_clarification == (not expected)
    exact_ok = skills_ok and got == expected and decision.chained == case.get("chained", False)
    detected += skills_ok
    exact += exact_ok

    result = "pass" if exact_ok else ("wrong order/chaining" if skills_ok else "FAIL")
    rows.append(
        f"| {number} | {case['prompt']} | {', '.join(expected) or 'clarify'} "
        f"| {', '.join(got) or 'clarify'} | {result} |"
    )
    print(number, result)
    time.sleep(4)  # stay under the free-tier rate limit

report = "\n".join(
    [
        "# Routing evaluation",
        "",
        f"Model: `{os.environ['MODEL_NAME']}`",
        "",
        f"- Skill detection: {detected}/{len(cases)}",
        f"- Detection with correct order and chaining: {exact}/{len(cases)}",
        "",
        "| # | Prompt | Expected | Got | Result |",
        "|---|---|---|---|---|",
        *rows,
    ]
)
(ROOT / "eval/report.md").write_text(report + "\n", encoding="utf-8")
print(f"skills {detected}/{len(cases)}, exact {exact}/{len(cases)}") 