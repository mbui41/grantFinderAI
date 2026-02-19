from __future__ import annotations

import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "grants_data.json"


def load_grants() -> list[dict[str, Any]]:
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def score_grant(profile: dict[str, Any], grant: dict[str, Any]) -> int:
    score = 0

    if profile.get("gpa", 0) >= grant.get("min_gpa", 0):
        score += 25

    if profile.get("major") in grant.get("majors", []):
        score += 20

    if profile.get("income", 10**9) <= grant.get("max_income", 10**9):
        score += 15

    if profile.get("citizenship") in grant.get("citizenship", []):
        score += 10

    student_tags = set(profile.get("tags", []))
    grant_tags = set(grant.get("tags", []))
    overlap = len(student_tags.intersection(grant_tags))
    score += min(overlap * 10, 30)

    return score


def recommend_grants(profile: dict[str, Any], top_n: int = 5) -> list[dict[str, Any]]:
    grants = load_grants()
    ranked = []

    for grant in grants:
        scored = grant.copy()
        scored["match_score"] = score_grant(profile, grant)
        ranked.append(scored)

    ranked.sort(key=lambda g: g["match_score"], reverse=True)
    return ranked[:top_n]


def generate_application_draft(profile: dict[str, Any], grant: dict[str, Any]) -> dict[str, str]:
    personal_statement = (
        f"I am {profile['name']}, a {profile['year']} student majoring in {profile['major']} "
        f"with a GPA of {profile['gpa']}. My goal is to use the {grant['name']} support "
        "to reduce financial pressure and focus on academic and career impact."
    )

    impact_statement = (
        f"With an annual family income of ${profile['income']:,}, this grant would help cover "
        f"essential tuition and learning costs. As a student interested in {', '.join(profile['tags'])}, "
        "I plan to apply my education to solve real community challenges."
    )

    resume_bullets = [
        f"- {profile['major']} student maintaining a {profile['gpa']} GPA.",
        f"- Demonstrated commitment to {', '.join(profile['tags'])}.",
        "- Actively seeking leadership, research, and volunteer opportunities.",
    ]

    return {
        "personal_statement": personal_statement,
        "impact_statement": impact_statement,
        "resume_bullets": "\n".join(resume_bullets),
    }
