#!/usr/bin/env python3
"""Validate the versioned source-reasoning curriculum structure."""
import json
from pathlib import Path

data = json.loads(Path("data/curriculum-foundations.v1.json").read_text(encoding="utf-8"))
errors = []
for field in ("schema_version", "curriculum_id", "title", "status", "lessons"):
    if field not in data:
        errors.append(f"Missing curriculum field: {field}")
lessons = data.get("lessons", [])
ids = [lesson.get("id") for lesson in lessons]
if not lessons:
    errors.append("Curriculum must contain at least one lesson")
if len(ids) != len(set(ids)):
    errors.append("Duplicate lesson IDs")
for lesson in lessons:
    for field in ("id", "version", "topic", "question", "hint", "point", "learning_objective", "evidence_class", "jurisdiction_applicability", "source_status", "answers"):
        if not lesson.get(field):
            errors.append(f"Lesson {lesson.get('id')} missing {field}")
    answers = lesson.get("answers", [])
    if len(answers) < 2:
        errors.append(f"Lesson {lesson.get('id')} needs at least two answers")
    if sum(1 for answer in answers if len(answer) >= 3 and answer[1] == 1) != 1:
        errors.append(f"Lesson {lesson.get('id')} must have exactly one correct answer")
    if any(len(answer) < 3 or not answer[0] or not answer[2] for answer in answers):
        errors.append(f"Lesson {lesson.get('id')} has an incomplete answer")
    if lesson.get("evidence_class") != "general_reasoning_only" or lesson.get("source_status") != "no_legal_conclusion":
        errors.append(f"Lesson {lesson.get('id')} must remain explicitly non-legal-conclusion practice")
if errors:
    print("Curriculum validation FAILED:")
    for error in errors:
        print("-", error)
    raise SystemExit(1)
print(f"Curriculum validation passed: {len(lessons)} lessons, unique IDs, answer keys and evidence-status labels.")
