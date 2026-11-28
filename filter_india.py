"""Filter India Internships dataset by category, stipend, mode, eligibility, month, or keyword."""

from __future__ import annotations

import argparse

from updater import MONTH_MAP, CSV_PATH, is_paid_stipend, load_csv, normalize_row, parse_open_months


def filter_opportunities(
    *,
    category: str = "",
    mode: str = "",
    search: str = "",
    paid_only: bool = False,
    month: str = "",
) -> list[dict[str, str]]:
    rows = [normalize_row(r) for r in load_csv(CSV_PATH)]
    target_month = MONTH_MAP.get(month.strip().lower()[:3]) if month.strip() else None

    matched: list[dict[str, str]] = []
    for r in rows:
        if category and category.lower() not in r["Category"].lower():
            continue
        if mode and mode.lower() != r["Mode"].lower():
            continue
        if paid_only and not is_paid_stipend(r.get("Stipend", "")):
            continue
        if target_month and target_month not in parse_open_months(r.get("Open Window", "")):
            continue
        if search:
            hay = " ".join(r.values()).lower()
            if search.lower() not in hay:
                continue
        matched.append(r)
    return matched


def main() -> None:
    parser = argparse.ArgumentParser(description="Search India Internships & Student Programs.")
    parser.add_argument("--category", default="")
    parser.add_argument("--mode", default="")
    parser.add_argument("--search", default="")
    parser.add_argument("--paid-only", action="store_true")
    parser.add_argument("--month", default="", help="3-letter month e.g. feb, mar, oct")
    args = parser.parse_args()

    results = filter_opportunities(
        category=args.category,
        mode=args.mode,
        search=args.search,
        paid_only=args.paid_only,
        month=args.month,
    )
    print(f"Found {len(results)} matching opportunities:")
    for r in results:
        print(f"- [{r['Category']}] {r['Organization']} — {r['Program/Role']} ({r['Open Window']} | {r['Stipend']}) -> {r['Application Link']}")


if __name__ == "__main__":
    main()
