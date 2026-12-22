#!/usr/bin/env python3
"""Validate the Ireland legal source register's structure and evidence-state safeguards."""
import json
from pathlib import Path

path = Path("data/legal-source-register.ie.v1.json")
data = json.loads(path.read_text(encoding="utf-8"))
errors = []
for field in ("schema_version", "registry_id", "title", "date_checked", "status", "records"):
    if not data.get(field):
        errors.append(f"Missing registry field: {field}")
records = data.get("records", [])
ids = [record.get("id") for record in records]
if len(ids) != len(set(ids)):
    errors.append("Duplicate source record IDs")
if not records:
    errors.append("Registry must contain source records")
required = ("id", "title", "issuer", "source_type", "legal_layer", "jurisdiction_ids",
            "airport_ids", "official_url", "legal_character", "territorial_scope",
            "personal_scope", "subject_scope", "current_text_status", "date_checked",
            "verification_status", "pinpoint_provisions", "review_notes",
            "dependent_lesson_ids")
allowed_states = {"discovered", "source_collected", "checked", "reviewed",
                  "scenario_ready", "published", "stale", "withdrawn"}
for record in records:
    for field in required:
        if field not in record or record[field] is None or record[field] == "":
            errors.append(f"{record.get('id', '<unknown>')} missing {field}")
    if record.get("verification_status") not in allowed_states:
        errors.append(f"{record.get('id')} has unknown verification_status")
    if not str(record.get("official_url", "")).startswith("https://"):
        errors.append(f"{record.get('id')} official_url must use HTTPS")
    if record.get("verification_status") in {"reviewed", "scenario_ready", "published"}:
        if not record.get("reviewer"):
            errors.append(f"{record.get('id')} advanced status requires reviewer")
        if not record.get("pinpoint_provisions"):
            errors.append(f"{record.get('id')} advanced status requires pinpoint provisions")
# This seed register is intentionally not allowed to promote records into legal instruction.
if data.get("status") == "research_seed_review_required":
    if any(r.get("verification_status") in {"reviewed", "scenario_ready", "published"} for r in records):
        errors.append("Research seed must not contain reviewed/published records")
if errors:
    print("Legal source register validation FAILED:")
    for error in errors:
        print("-", error)
    raise SystemExit(1)
print(f"Legal source register validation passed: {len(records)} records, unique IDs, required metadata and review safeguards.")
