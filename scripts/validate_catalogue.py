#!/usr/bin/env python3
"""Validate the CICAN airport catalogue's structural integrity."""
import json
from pathlib import Path

catalogue = json.loads(Path("data/airport-catalogue.v1.json").read_text(encoding="utf-8"))
errors = []
required_top = ["schema_version", "jurisdictions", "regional_packs", "country_packs", "airports"]
for key in required_top:
    if key not in catalogue:
        errors.append(f"Missing top-level field: {key}")

def unique_ids(items, label):
    ids = [item.get("id") for item in items]
    if any(not value for value in ids):
        errors.append(f"{label}: every record needs an id")
    if len(ids) != len(set(ids)):
        errors.append(f"{label}: duplicate IDs found")
    return set(ids)

jurisdictions = catalogue.get("jurisdictions", [])
regional = catalogue.get("regional_packs", [])
countries = catalogue.get("country_packs", [])
airports = catalogue.get("airports", [])
jurisdiction_ids = unique_ids(jurisdictions, "jurisdictions")
regional_ids = unique_ids(regional, "regional_packs")
country_ids = unique_ids(countries, "country_packs")
unique_ids(airports, "airports")

for item in jurisdictions:
    if item.get("national_pack_id") not in country_ids:
        errors.append(f"Jurisdiction {item.get('id')} references an unknown national pack")
    for pack_id in item.get("regional_pack_ids", []):
        if pack_id not in regional_ids:
            errors.append(f"Jurisdiction {item.get('id')} references unknown regional pack {pack_id}")
for item in countries:
    if item.get("jurisdiction_id") not in jurisdiction_ids:
        errors.append(f"Country pack {item.get('id')} references unknown jurisdiction")
for airport in airports:
    if airport.get("jurisdiction_id") not in jurisdiction_ids:
        errors.append(f"Airport {airport.get('id')} references unknown jurisdiction")
    for field in ("official_name", "iata", "icao", "country_code", "profile_status"):
        if not airport.get(field):
            errors.append(f"Airport {airport.get('id')} missing {field}")
    for source in airport.get("airport_specific_sources", []):
        for field in ("id", "title", "instrument", "issuer", "url", "source_type", "verification_status"):
            if not source.get(field):
                errors.append(f"Source on {airport.get('id')} missing {field}")
        if source.get("verification_status") == "verified":
            errors.append(f"Source {source.get('id')} cannot be marked verified by catalogue structural validation")

if errors:
    print("Catalogue validation FAILED:")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)
print(f"Catalogue validation passed: {len(airports)} airports, {len(jurisdiction_ids)} jurisdictions, {len(regional_ids)} regional packs, {len(country_ids)} country packs.")
