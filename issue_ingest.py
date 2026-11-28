"""Parse GitHub Issue form submissions and add validated India internship programs to CSV."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from updater import CSV_PATH, load_csv, normalize_row, run_update, write_csv


def parse_issue_form(body: str) -> dict[str, str]:
    sections = re.split(r"(?m)^###\s+", body or "")
    parsed: dict[str, str] = {}
    for sec in sections:
        if not sec.strip():
            continue
        lines = sec.strip().splitlines()
        key = lines[0].strip().lower()
        val = "\n".join(ln.strip() for ln in lines[1:] if ln.strip() and ln.strip() != "_No response_")
        parsed[key] = val
    return parsed


def ingest_submission(body: str, *, csv_path: Path = CSV_PATH) -> dict[str, str]:
    fields = parse_issue_form(body)
    org = fields.get("organization / institute / ministry", "").strip()
    role = fields.get("program / internship name", "").strip()
    category = fields.get("category", "Private Tech").strip()
    link = fields.get("official application link (https://...)", "").strip()

    if not org or not role or not link.startswith(("http://", "https://")):
        raise ValueError("Organization, Program name, and valid HTTP/HTTPS application link are required.")

    existing = load_csv(csv_path)
    for row in existing:
        if row["Organization"].strip().lower() == org.lower() and row["Program/Role"].strip().lower() == role.lower():
            raise ValueError(f"Duplicate entry already exists for {org} — {role}.")

    new_row = normalize_row(
        {
            "Organization": org,
            "Program/Role": role,
            "Category": category,
            "Domain": fields.get("domain / field", "General"),
            "Location": fields.get("location", "Pan-India"),
            "Mode": fields.get("mode", "Onsite"),
            "Eligibility": fields.get("eligibility", "College Students"),
            "Open Window": fields.get("typical open window / months", "Year-Round"),
            "Deadline": fields.get("deadline (yyyy-mm-dd / seasonal / rolling)", "Seasonal"),
            "Stipend": fields.get("stipend / perks", "See Portal"),
            "Perks": "Community Verified Submission",
            "Application Link": link,
            "Source": "Community Issue",
        }
    )
    existing.append(new_row)
    write_csv(existing, csv_path)
    return new_row


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest community internship submission issue.")
    parser.add_argument("--body", required=True)
    args = parser.parse_args()
    added = ingest_submission(args.body)
    run_update(sync_network=False)
    print(f"Added: {added['Organization']} — {added['Program/Role']}")


if __name__ == "__main__":
    main()
