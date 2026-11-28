#!/usr/bin/env python3
"""Deterministic validator for demystify skill structure and eval transcripts."""

import json
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = Path(__file__).resolve().parent / "results"


def check_skill_files() -> list[dict]:
    checks = []
    skill_md = SKILL_DIR / "SKILL.md"
    protocol_md = SKILL_DIR / "references" / "pedagogy-protocol.md"

    checks.append({
        "name": "skill_md_exists",
        "passed": skill_md.exists(),
        "detail": str(skill_md),
    })
    checks.append({
        "name": "protocol_md_exists",
        "passed": protocol_md.exists(),
        "detail": str(protocol_md),
    })
    if skill_md.exists():
        text = skill_md.read_text(encoding="utf-8")
        has_frontmatter = text.startswith("---\n") and "\nname: demystify\n" in text
        has_all_modes = all(
            m in text
            for m in [
                "Mode 1: Aristotelian Briefing",
                "Mode 2: Socratic SME Tutor",
                "Mode 3: Jargon Decoder",
                "Mode 4: SME Stress-Test",
            ]
        )
        checks.append({
            "name": "valid_frontmatter",
            "passed": has_frontmatter,
            "detail": "YAML frontmatter with name: demystify",
        })
        checks.append({
            "name": "all_four_modes_defined",
            "passed": has_all_modes,
            "detail": "Modes 1-4 present in SKILL.md",
        })
    return checks


def check_mode1(text: str) -> list[dict]:
    lower = text.lower()
    has_causes = all(k in lower for k in ["purpose", "parts", "blueprint", "engine"])
    word_count = len(text.split())
    return [
        {"name": "mode1_has_four_causes", "passed": has_causes, "detail": "Purpose/Parts/Blueprint/Engine present"},
        {"name": "mode1_concise_under_650_words", "passed": word_count <= 650, "detail": f"word_count={word_count}"},
    ]


def check_mode2_turns(turns: list[str]) -> list[dict]:
    checks = []
    t1 = turns[0] if turns else ""
    has_skill_map = bool(re.search(r"[0-5]/5", t1))
    checks.append({"name": "mode2_shows_skill_map", "passed": has_skill_map, "detail": "0/5-5/5 scale present in turn 1"})
    for idx, turn in enumerate(turns, 1):
        q_count = turn.count("?")
        checks.append({
            "name": f"mode2_turn{idx}_single_question",
            "passed": 1 <= q_count <= 2,
            "detail": f"question_marks={q_count}",
        })
    return checks


def check_mode3(text: str) -> list[dict]:
    table_rows = [line for line in text.splitlines() if line.strip().startswith("|") and line.strip().endswith("|")]
    return [
        {"name": "mode3_has_markdown_table", "passed": len(table_rows) >= 5, "detail": f"table_rows={len(table_rows)}"},
    ]


def check_mode4(text: str) -> list[dict]:
    lower = text.lower()
    has_sections = all(k in lower for k in ["tradeoff", "failure", "question"])
    return [
        {"name": "mode4_has_tradeoffs_failures_questions", "passed": has_sections, "detail": "All 3 SME sections present"},
    ]


def main() -> int:
    report = {"skill_checks": check_skill_files(), "eval_checks": {}}
    if RESULTS_DIR.exists():
        for path in sorted(RESULTS_DIR.glob("eval_*.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            mode = data.get("mode")
            if mode == "mode1":
                report["eval_checks"][path.stem] = check_mode1(data.get("output", ""))
            elif mode == "mode2":
                report["eval_checks"][path.stem] = check_mode2_turns(data.get("turns", []))
            elif mode == "mode3":
                report["eval_checks"][path.stem] = check_mode3(data.get("output", ""))
            elif mode == "mode4":
                report["eval_checks"][path.stem] = check_mode4(data.get("output", ""))

    all_checks = report["skill_checks"] + [c for lst in report["eval_checks"].values() for c in lst]
    passed = sum(1 for c in all_checks if c["passed"])
    report["summary"] = {"passed": passed, "total": len(all_checks), "all_passed": passed == len(all_checks)}
    print(json.dumps(report, indent=2))
    return 0 if report["summary"]["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
