"""Fetch live India-focused & remote internships from public no-auth ATS boards."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

INTERN_TITLE_RE = re.compile(
    r"\b(intern|internship|internships|co-op|apprentice|fellow|summer analyst|student trainee)\b",
    re.IGNORECASE,
)
INDIA_LOC_RE = re.compile(
    r"\b(india|bengaluru|bangalore|mumbai|delhi|ncr|noida|gurugram|gurgaon|hyderabad|pune|chennai|kolkata|ahmedabad|jaipur|indore)\b",
    re.IGNORECASE,
)
REMOTE_INDIA_RE = re.compile(r"\b(remote|anywhere|worldwide|apac|global)\b", re.IGNORECASE)
DEFAULT_TIMEOUT_SEC = 10
USER_AGENT = "India-Internships-Hub-Bot/1.0 (+https://github.com/hemant2ai/India-Internships-Hub)"


def _fetch_json(url: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def infer_india_location_and_mode(location: str, *, remote_flag: bool = False, workplace_type: str = "") -> tuple[str, str, bool]:
    """Return (clean_location, mode, is_india_eligible)."""
    loc = (location or "").strip()
    lower = loc.lower()
    is_india = bool(INDIA_LOC_RE.search(lower))
    is_remote = remote_flag or "remote" in lower or workplace_type.strip().lower() == "remote"

    # Match Indian cities or global remote roles open to India
    eligible = is_india or (is_remote and ("us only" not in lower and "united states only" not in lower and "eu only" not in lower))
    if is_india and is_remote:
        mode = "Remote"
    elif "hybrid" in lower or workplace_type.strip().lower() == "hybrid":
        mode = "Hybrid"
    elif is_remote:
        mode = "Remote"
    else:
        mode = "Onsite"

    clean_loc = loc or ("Remote (India Eligible)" if mode == "Remote" else "India")
    return clean_loc, mode, eligible


def _parse_iso_date(value: Any) -> str:
    if isinstance(value, (int, float)):
        ts = float(value)
        if ts > 1e11:
            ts /= 1000.0
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
    if isinstance(value, str) and value.strip():
        m = re.match(r"(\d{4}-\d{2}-\d{2})", value.strip())
        if m:
            return m.group(1)
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _make_live_row(org: str, role: str, board: dict[str, Any], loc: str, mode: str, posted: str, url: str, source: str) -> dict[str, str]:
    return {
        "Organization": org,
        "Program/Role": role,
        "Category": board.get("category") or "Private Tech",
        "Domain": board.get("domain") or "Software / Engineering",
        "Location": loc,
        "Mode": mode,
        "Eligibility": "UG / PG Students & Recent Graduates",
        "Open Window": "Live Opening",
        "Deadline": "Rolling",
        "Stipend": "Paid (Company Standard)",
        "Perks": f"Live ATS Opening (Posted {posted})",
        "Application Link": url,
        "Status": "Rolling",
        "Source": source,
    }


def fetch_greenhouse_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        url = str(job.get("absolute_url") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        raw_loc = str((job.get("location") or {}).get("name") or "")
        loc, mode, eligible = infer_india_location_and_mode(raw_loc)
        if not eligible:
            continue
        posted = _parse_iso_date(job.get("updated_at") or job.get("first_published"))
        out.append(_make_live_row(org, title, board, loc, mode, posted, url, "Greenhouse"))
    return out


def fetch_lever_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://api.lever.co/v0/postings/{slug}?mode=json")
    out: list[dict[str, str]] = []
    for job in (data if isinstance(data, list) else []):
        title = str(job.get("text") or "").strip()
        url = str(job.get("hostedUrl") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        cats = job.get("categories") or {}
        raw_loc = str(cats.get("location") or "")
        wp = str(job.get("workplaceType") or "")
        loc, mode, eligible = infer_india_location_and_mode(raw_loc, workplace_type=wp)
        if not eligible:
            continue
        out.append(_make_live_row(org, title, board, loc, mode, _parse_iso_date(job.get("createdAt")), url, "Lever"))
    return out


def fetch_ashby_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        url = str(job.get("jobUrl") or job.get("applyUrl") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        raw_loc = str(job.get("location") or "")
        wp = str(job.get("workplaceType") or "")
        loc, mode, eligible = infer_india_location_and_mode(raw_loc, remote_flag=bool(job.get("isRemote")), workplace_type=wp)
        if not eligible:
            continue
        out.append(_make_live_row(org, title, board, loc, mode, _parse_iso_date(job.get("publishedAt")), url, "Ashby"))
    return out


def fetch_remotive(url: str, fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    data = fetch_fn(url)
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        apply_url = str(job.get("url") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        raw_loc = str(job.get("candidate_required_location") or "Worldwide")
        if not (INDIA_LOC_RE.search(raw_loc) or REMOTE_INDIA_RE.search(raw_loc)):
            continue
        org = str(job.get("company_name") or "Remote Startup").strip()
        posted = _parse_iso_date(job.get("publication_date"))
        out.append(
            _make_live_row(org, title, {"category": "Private Tech", "domain": "Remote Tech"}, raw_loc, "Remote", posted, apply_url, "Remotive")
        )
    return out


def sync_india_opportunities(sources_path: Path, fetch_fn: Any = _fetch_json) -> dict[str, Any]:
    """Fetch India-eligible internships across all configured public ATS feeds cleanly."""
    if not sources_path.exists():
        return {"rows": [], "errors": [], "fetched_total": 0}
    cfg = json.loads(sources_path.read_text(encoding="utf-8"))
    rows: list[dict[str, str]] = []
    errors: list[str] = []

    feed_groups = (
        ("greenhouse_boards", fetch_greenhouse_board),
        ("lever_boards", fetch_lever_board),
        ("ashby_boards", fetch_ashby_board),
    )
    for key, fn in feed_groups:
        for board in cfg.get(key, []):
            try:
                rows.extend(fn(board, fetch_fn=fetch_fn))
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError, OSError) as exc:
                errors.append(f"{board.get('slug')}: {exc}")

    rem = cfg.get("remotive") or {}
    if rem.get("enabled") and rem.get("url"):
        try:
            rows.extend(fetch_remotive(rem["url"], fetch_fn=fetch_fn))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError, OSError) as exc:
            errors.append(f"remotive: {exc}")

    return {"rows": rows, "errors": errors, "fetched_total": len(rows)}
