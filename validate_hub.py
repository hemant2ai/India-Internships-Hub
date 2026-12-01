"""JSON Schema validation layer for India-Internships-Hub."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import jsonschema

REPO_ROOT = Path(__file__).resolve().parent

OPPORTUNITY_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": [
        "Organization",
        "Program/Role",
        "Category",
        "Location",
        "Mode",
        "Open Window",
        "Deadline",
        "Stipend",
        "Application Link",
        "Status",
        "Source",
        "Last Verified",
    ],
    "properties": {
        "Organization": {"type": "string", "minLength": 1},
        "Program/Role": {"type": "string", "minLength": 1},
        "Category": {
            "type": "string",
            "enum": [
                "Government & PSU",
                "IIT / IISc / NIT Research",
                "IIM & Management",
                "Law & Public Policy",
                "Design & Product",
                "Student Programs & Fellowships",
                "Private Tech",
                "Finance & Consulting",
            ],
        },
        "Mode": {"type": "string", "enum": ["Onsite", "Hybrid", "Remote"]},
        "Application Link": {"type": "string", "pattern": r"^https?://"},
        "Status": {
            "type": "string",
            "enum": ["Open Now", "Rolling", "Seasonal Window", "Closing Soon", "Expired"],
        },
        "Last Verified": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
        "open_months": {"type": "array", "items": {"type": "integer", "minimum": 1, "maximum": 12}},
        "is_paid": {"type": "boolean"},
    },
}

HUB_JSON_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["generated_at", "as_of_date", "total", "opportunities"],
    "properties": {
        "total": {"type": "integer", "minimum": 1},
        "opportunities": {"type": "array", "items": OPPORTUNITY_SCHEMA},
    },
}

FACULTY_SCHEMA: dict[str, Any] = {
    "type": "array",
    "minItems": 5,
    "items": {
        "type": "object",
        "required": ["institute", "focus", "best_email_window", "directory_url", "tip"],
        "properties": {"directory_url": {"type": "string", "pattern": r"^https?://"}},
    },
}

PREP_SCHEMA: dict[str, Any] = {
    "type": "array",
    "minItems": 5,
    "items": {
        "type": "object",
        "required": ["program", "cgpa_reality", "selection_rounds", "prep_focus"],
    },
}


def validate_all(repo_root: Path = REPO_ROOT) -> None:
    hub_data = json.loads((repo_root / "data" / "india_internships.json").read_text(encoding="utf-8"))
    jsonschema.validate(instance=hub_data, schema=HUB_JSON_SCHEMA)

    for opp in hub_data["opportunities"]:
        if "unstop.com" in opp["Application Link"].lower():
            raise ValueError(f"Generic aggregator URL prohibited: {opp['Organization']} -> {opp['Application Link']}")

    faculty = json.loads((repo_root / "data" / "faculty_portals.json").read_text(encoding="utf-8"))
    jsonschema.validate(instance=faculty, schema=FACULTY_SCHEMA)

    prep = json.loads((repo_root / "data" / "selection_prep.json").read_text(encoding="utf-8"))
    jsonschema.validate(instance=prep, schema=PREP_SCHEMA)


if __name__ == "__main__":
    validate_all()
    print("All India-Internships-Hub JSON schemas validated cleanly.")
