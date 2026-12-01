"""Central dataset updater, 12-month seasonal window parser, .ics calendar builder, JSON/README exporter."""

from __future__ import annotations

import argparse
import csv
import json
import re
import urllib.error
import urllib.request
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from sync_india_live import sync_india_opportunities

REPO_ROOT = Path(__file__).resolve().parent
CSV_PATH = REPO_ROOT / "India_Internships.csv"
JSON_PATH = REPO_ROOT / "data" / "india_internships.json"
FACULTY_PATH = REPO_ROOT / "data" / "faculty_portals.json"
PREP_PATH = REPO_ROOT / "data" / "selection_prep.json"
TEMPLATES_DIR = REPO_ROOT / "templates"
ICS_PATH = REPO_ROOT / "assets" / "internships.ics"
RSS_PATH = REPO_ROOT / "assets" / "feed.xml"
SOURCES_PATH = REPO_ROOT / "sources.json"
README_PATH = REPO_ROOT / "README.md"

FIELDNAMES = [
    "Organization",
    "Program/Role",
    "Category",
    "Domain",
    "Location",
    "Mode",
    "Eligibility",
    "Open Window",
    "Deadline",
    "Stipend",
    "Perks",
    "Application Link",
    "Status",
    "Source",
    "Last Verified",
]

MONTH_MAP = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}
MONTH_NAMES = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

STATS_START = "<!-- LIVE_STATS:START -->"
STATS_END = "<!-- LIVE_STATS:END -->"
CAT_START = "<!-- CATEGORY_BREAKDOWN:START -->"
CAT_END = "<!-- CATEGORY_BREAKDOWN:END -->"
TABLE_START = "<!-- LIVE_TABLE:START -->"
TABLE_END = "<!-- LIVE_TABLE:END -->"


def parse_open_months(open_window: str) -> list[int]:
    """Parse free-text window ('Feb - Mar', 'Oct - Mar', 'Year-Round', 'Jan - Apr & Oct') into month numbers 1..12."""
    text = (open_window or "").strip().lower()
    if not text or any(k in text for k in ("year-round", "year round", "rolling", "every month", "live opening")):
        return list(range(1, 13))

    months: set[int] = set()
    # Handle ranges like 'feb - mar' or 'oct - mar' (wrap around Dec -> Jan)
    for m_start, m_end in re.findall(r"\b([a-z]{3})\s*[-–/]\s*([a-z]{3})\b", text):
        if m_start in MONTH_MAP and m_end in MONTH_MAP:
            s, e = MONTH_MAP[m_start], MONTH_MAP[m_end]
            cur = s
            while True:
                months.add(cur)
                if cur == e:
                    break
                cur = 1 if cur == 12 else cur + 1

    # Handle standalone month tokens like '& oct', 'feb/jun/sep'
    for tok in re.findall(r"\b([a-z]{3})\b", text):
        if tok in MONTH_MAP:
            months.add(MONTH_MAP[tok])

    return sorted(months) if months else list(range(1, 13))


def compute_status(row: dict[str, str], today: date | None = None) -> str:
    ref = today or datetime.now(timezone.utc).date()
    dl = (row.get("Deadline") or "").strip()
    win = (row.get("Open Window") or "").strip()

    if dl.lower() == "rolling":
        return "Rolling"
    if re.match(r"^\d{4}-\d{2}-\d{2}$", dl):
        dl_date = datetime.strptime(dl, "%Y-%m-%d").date()
        if dl_date < ref:
            return "Expired"
        return "Closing Soon" if (dl_date - ref).days <= 14 else "Open Now"

    open_months = parse_open_months(win)
    if len(open_months) < 12 and ref.month in open_months:
        return "Open Now"
    if dl.lower() == "seasonal" or len(open_months) < 12:
        return "Seasonal Window"
    return "Rolling"


def is_paid_stipend(stipend_text: str) -> bool:
    low = (stipend_text or "").strip().lower()
    if not low or "unpaid" in low:
        return False
    return any(k in low for k in ("inr", "usd", "paid", "fellowship", "varies", "grant", "bootcamp"))


def normalize_row(row: dict[str, Any], today: date | None = None) -> dict[str, str]:
    cleaned = {col: str(row.get(col) or "").strip() for col in FIELDNAMES}
    if not cleaned["Source"]:
        cleaned["Source"] = "Curated"
    if not cleaned["Last Verified"]:
        cleaned["Last Verified"] = (today or datetime.now(timezone.utc).date()).isoformat()
    cleaned["Status"] = compute_status(cleaned, today=today)
    return cleaned


def load_csv(csv_path: Path = CSV_PATH) -> list[dict[str, str]]:
    if not csv_path.exists():
        return []
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh) if any(str(v or "").strip() for v in r.values())]


def write_csv(rows: list[dict[str, str]], csv_path: Path = CSV_PATH) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDNAMES)
        w.writeheader()
        for r in rows:
            w.writerow({col: r.get(col, "") for col in FIELDNAMES})


def generate_ics_calendar(
    rows: list[dict[str, str]],
    ics_path: Path = ICS_PATH,
    *,
    year: int | None = None,
) -> Path:
    """Create a downloadable .ics calendar file reminding students on Day 1 of each seasonal window."""
    target_year = year or datetime.now(timezone.utc).year
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//India-Internships-Hub//EN",
        "CALSCALE:GREGORIAN",
        "X-WR-CALNAME:India Internships & IIT/IIM/Govt Deadlines",
    ]
    for idx, row in enumerate(rows, start=1):
        months = parse_open_months(row.get("Open Window", ""))
        if len(months) == 12:
            continue  # Skip year-round rolling items so calendar stays sharp for seasonal windows
        first_month = months[0]
        dt_str = f"{target_year}{first_month:02d}01"
        summary = f"[Apply Window] {row['Organization']} - {row['Program/Role']}"
        desc = f"Stipend: {row['Stipend']} | Eligibility: {row['Eligibility']} | Link: {row['Application Link']}"
        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:india-intern-{idx}-{dt_str}@hemant2ai",
                f"DTSTART;VALUE=DATE:{dt_str}",
                f"DTEND;VALUE=DATE:{dt_str}",
                f"SUMMARY:{summary}",
                f"DESCRIPTION:{desc}",
                f"URL:{row['Application Link']}",
                "END:VEVENT",
            ]
        )
    lines.append("END:VCALENDAR")
    ics_path.parent.mkdir(parents=True, exist_ok=True)
    ics_path.write_text("\r\n".join(lines) + "\r\n", encoding="utf-8")
    return ics_path


def generate_rss_feed(rows: list[dict[str, str]], rss_path: Path = RSS_PATH, *, max_items: int = 40) -> Path:
    """Emit an RSS 2.0 XML feed of active, rolling, and live India internships for Discord/Telegram/Feedly."""
    now_rfc = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    featured = [r for r in rows if r["Status"] in ("Open Now", "Rolling", "Closing Soon")][:max_items]
    items_xml: list[str] = []
    for r in featured:
        title = xml_escape(f"[{r['Category']}] {r['Organization']} — {r['Program/Role']}")
        link = xml_escape(r["Application Link"])
        desc = xml_escape(f"Stipend: {r['Stipend']} | Window: {r['Open Window']} | Mode: {r['Mode']} | Eligibility: {r['Eligibility']}")
        items_xml.append(
            f"    <item>\n"
            f"      <title>{title}</title>\n"
            f"      <link>{link}</link>\n"
            f"      <guid isPermaLink=\"false\">{xml_escape(r['Organization'] + '::' + r['Program/Role'])}</guid>\n"
            f"      <description>{desc}</description>\n"
            f"      <pubDate>{now_rfc}</pubDate>\n"
            f"    </item>"
        )

    rss_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n'
        "  <channel>\n"
        "    <title>India Internships &amp; Student Programs Hub</title>\n"
        "    <link>https://hemant2ai.github.io/India-Internships-Hub/</link>\n"
        "    <description>Auto-updated Indian Government, IIT/IISc/IIM, Student Fellowships &amp; Private Tech Internships.</description>\n"
        f"    <lastBuildDate>{now_rfc}</lastBuildDate>\n"
        + "\n".join(items_xml)
        + "\n  </channel>\n</rss>\n"
    )
    rss_path.parent.mkdir(parents=True, exist_ok=True)
    rss_path.write_text(rss_doc, encoding="utf-8")
    return rss_path


def check_links(rows: list[dict[str, str]], *, timeout: int = 6) -> list[dict[str, Any]]:
    """Audit unique application URLs and return list of unreachable/erroring links."""
    seen: set[str] = set()
    failures: list[dict[str, Any]] = []
    for r in rows:
        url = r.get("Application Link", "").strip()
        if not url.startswith(("http://", "https://")) or url in seen:
            continue
        seen.add(url)
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "India-Internships-LinkCheck/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if resp.status >= 400:
                    failures.append({"url": url, "status": resp.status, "organization": r["Organization"]})
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 405):  # Many govt/corporate sites block HEAD or bots cleanly with 403/405
                continue
            failures.append({"url": url, "status": exc.code, "organization": r["Organization"]})
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            failures.append({"url": url, "status": str(exc), "organization": r["Organization"]})
    return failures


def _load_optional_json(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def _load_templates(t_dir: Path = TEMPLATES_DIR) -> list[dict[str, str]]:
    if not t_dir.exists():
        return []
    items: list[dict[str, str]] = []
    for p in sorted(t_dir.iterdir()):
        if p.is_file() and p.suffix in (".txt", ".md"):
            items.append(
                {
                    "filename": p.name,
                    "title": p.stem.replace("_", " ").title(),
                    "content": p.read_text(encoding="utf-8"),
                }
            )
    return items


def write_json_export(
    rows: list[dict[str, str]],
    json_path: Path = JSON_PATH,
    today: date | None = None,
) -> dict[str, Any]:
    ref = today or datetime.now(timezone.utc).date()
    cat_counts = Counter(r["Category"] for r in rows)
    status_counts = Counter(r["Status"] for r in rows)
    paid_count = sum(1 for r in rows if is_paid_stipend(r.get("Stipend", "")))

    enriched_rows = []
    month_counts = {str(m): 0 for m in range(1, 13)}
    for r in rows:
        months = parse_open_months(r.get("Open Window", ""))
        for m in months:
            month_counts[str(m)] += 1
        enriched_rows.append(
            {
                **r,
                "open_months": months,
                "is_paid": is_paid_stipend(r.get("Stipend", "")),
            }
        )

    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "as_of_date": ref.isoformat(),
        "total": len(rows),
        "paid_count": paid_count,
        "status_counts": dict(status_counts),
        "category_counts": dict(cat_counts),
        "month_counts": month_counts,
        "faculty_portals": _load_optional_json(FACULTY_PATH),
        "selection_prep": _load_optional_json(PREP_PATH),
        "templates": _load_templates(),
        "opportunities": enriched_rows,
    }
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return payload


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pat = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    rep = f"{start}\n{body}\n{end}"
    return pat.sub(rep, text, count=1) if pat.search(text) else text


def _md_safe(val: str) -> str:
    return (val or "").replace("|", "\\|").replace("\n", " ").strip()


def update_readme(rows: list[dict[str, str]], payload: dict[str, Any], readme_path: Path = README_PATH) -> None:
    if not readme_path.exists():
        return
    content = readme_path.read_text(encoding="utf-8")

    cats = payload["category_counts"]
    stats_md = (
        f"_Last auto-sync: `{payload['generated_at']}` • **{payload['total']} Opportunities Tracked** • "
        f"**{payload['paid_count']} Paid / Funded** • **{payload['status_counts'].get('Open Now', 0) + payload['status_counts'].get('Rolling', 0)} Open / Rolling Right Now**_"
    )
    content = _replace_block(content, STATS_START, STATS_END, stats_md)

    cat_lines = [
        "| Category | Programs Tracked | Highlights |",
        "|---|---:|---|",
        f"| **Government & PSU** | {cats.get('Government & PSU', 0)} | PM Internship, AICTE/TULIP, MeitY, NITI Aayog, RBI, ISRO, DRDO, BARC, SEBI, MEA, NIC |",
        f"| **IIT / IISc / NIT Research** | {cats.get('IIT / IISc / NIT Research', 0)} | All Major IITs (SRFP/SFP/SURGE/SPARK/SURE/SRIP), IISc, IISERs, IIITs, IAS-INSA-NASI, TIFR, ISI/CMI |",
        f"| **IIM & Management** | {cats.get('IIM & Management', 0)} | IIM A/B/C/K/L/I/Shillong/Ranchi/Trichy RAs & NSRCEL, XLRI, MDI, ISB Hyderabad |",
        f"| **Law & Public Policy** | {cats.get('Law & Public Policy', 0)} | Supreme Court, CCI, NHRC, Law Commission, PRS LAMP Fellowship |",
        f"| **Design & Product** | {cats.get('Design & Product', 0)} | IDC IIT Bombay, NID Ahmedabad, Flipkart/Razorpay APM Programs |",
        f"| **Student Programs & Fellowships** | {cats.get('Student Programs & Fellowships', 0)} | GSoC, LFX, Outreachy, C4GT, Amazon ML School, Flipkart GRiD, Campus Experts, Uber HackTag |",
        f"| **Private Tech** | {cats.get('Private Tech', 0)} | Google India, Microsoft, NVIDIA, Adobe, Atlassian, Zerodha, Razorpay + Live ATS Feeds |",
        f"| **Finance & Consulting** | {cats.get('Finance & Consulting', 0)} | Goldman Sachs, JPMorgan CFG, D.E. Shaw, Morgan Stanley, BCG/Bain/McKinsey, Tata Steel / L&T / ITC |",
    ]
    content = _replace_block(content, CAT_START, CAT_END, "\n".join(cat_lines))

    tbl_lines = [
        "| Category | Organization | Program / Role | Open Window | Stipend | Status | Apply |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        link = r["Application Link"]
        label = "Apply Direct" if r.get("Source") in ("Greenhouse", "Lever", "Ashby", "SmartRecruiters", "SimplifyJobs", "Workable", "Recruitee", "Remotive") else "Program Portal"
        apply_cell = f"[{label}]({link})" if link.startswith(("http://", "https://")) else _md_safe(link)
        tbl_lines.append(
            f"| `{_md_safe(r['Category'])}` | **{_md_safe(r['Organization'])}** | {_md_safe(r['Program/Role'])} | "
            f"{_md_safe(r['Open Window'])} | {_md_safe(r['Stipend'])} | `{_md_safe(r['Status'])}` | {apply_cell} |"
        )
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(tbl_lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(*, sync_network: bool = True, today: date | None = None) -> dict[str, Any]:
    ref_date = today or datetime.now(timezone.utc).date()
    raw_rows = load_csv()
    curated = [normalize_row(r, today=ref_date) for r in raw_rows if r.get("Source", "Curated") == "Curated" or r.get("Category") != "Private Tech"]
    # Keep all non-ATS curated entries plus any user-submitted entries
    live_sources = {"Greenhouse", "Lever", "Ashby", "SmartRecruiters", "SimplifyJobs", "Workable", "Recruitee", "Remotive"}
    preserved = [normalize_row(r, today=ref_date) for r in raw_rows if r.get("Source") not in live_sources]
    previous_live = [normalize_row(r, today=ref_date) for r in raw_rows if r.get("Source") in live_sources]

    sync_errors: list[str] = []
    if sync_network:
        live_res = sync_india_opportunities(SOURCES_PATH)
        sync_errors = live_res["errors"]
        live_rows = [normalize_row(r, today=ref_date) for r in live_res["rows"]]
    else:
        live_rows = previous_live

    seen: set[tuple[str, str]] = set()
    seen_urls: set[str] = set()
    merged: list[dict[str, str]] = []
    for item in [*preserved, *live_rows]:
        key = (item["Organization"].lower(), item["Program/Role"].lower())
        norm_url = item["Application Link"].strip().rstrip("/").lower()
        is_ats = item.get("Source") in live_sources
        if key in seen or (is_ats and norm_url and norm_url in seen_urls):
            continue
        seen.add(key)
        if norm_url:
            seen_urls.add(norm_url)
        merged.append(item)

    write_csv(merged)
    payload = write_json_export(merged, today=ref_date)
    generate_ics_calendar(merged, year=ref_date.year)
    generate_rss_feed(merged)
    update_readme(merged, payload)
    payload["sync_errors"] = sync_errors
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Update India Internships & Student Programs Hub.")
    parser.add_argument("--no-sync", action="store_true", help="Skip live ATS network fetch and rebuild from local CSV.")
    parser.add_argument("--check-links", action="store_true", help="Verify all portal URLs return HTTP < 400.")
    args = parser.parse_args()
    res = run_update(sync_network=not args.no_sync)
    print(
        f"Synced {res['total']} opportunities ({res['paid_count']} paid) | "
        f"Categories: {res['category_counts']} | Live errors: {len(res['sync_errors'])}"
    )
    if args.check_links:
        bad = check_links(res["opportunities"])
        print(f"Link check completed: {len(bad)} flagged link(s): {bad}")


if __name__ == "__main__":
    main()
