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
    r"\b(intern|internship|internships|co-op|apprentice|fellow|summer analyst|student trainee|graduate engineer trainee|research intern)\b",
    re.IGNORECASE,
)
_SENIOR_EXCLUDE_RE = re.compile(r"\b(sr\.?|senior|director|vp|vice president|principal|staff|manager)\b", re.IGNORECASE)
INDIA_LOC_RE = re.compile(
    r"\b(india|bengaluru|bangalore|mumbai|delhi|ncr|noida|gurugram|gurgaon|hyderabad|pune|chennai|kolkata|ahmedabad|jaipur|indore)\b",
    re.IGNORECASE,
)
GLOBAL_REMOTE_RE = re.compile(r"\b(worldwide|anywhere|global|all regions)\b", re.IGNORECASE)
NON_INDIA_LOC_RE = re.compile(
    r"\b(us|usa|united states|california|san francisco|sf|new york|nyc|seattle|austin|boston|chicago|texas|washington|"
    r"canada|toronto|vancouver|uk|united kingdom|london|dublin|ireland|europe|eu|emea|germany|berlin|munich|"
    r"france|paris|netherlands|amsterdam|spain|madrid|poland|warsaw|serbia|belgrade|latam|brazil|mexico|"
    r"argentina|americas|north america|australia|sydney|melbourne|singapore|tokyo|japan|korea|china|israel|tel aviv)\b",
    re.IGNORECASE,
)
DEFAULT_TIMEOUT_SEC = 10
STALE_ATS_DAYS = 90
MAX_PER_ORG_ATS = 4
USER_AGENT = "India-Internships-Hub-Bot/1.0 (+https://github.com/hemant2ai/India-Internships-Hub)"


def _fetch_json(url: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def infer_india_location_and_mode(location: str, *, remote_flag: bool = False, workplace_type: str = "") -> tuple[str, str, bool]:
    """Return (clean_location, mode, is_india_eligible) with strict India/Worldwide checks."""
    loc = (location or "").strip()
    lower = loc.lower()
    wp_low = workplace_type.strip().lower()
    is_india = bool(INDIA_LOC_RE.search(lower))
    is_global = bool(GLOBAL_REMOTE_RE.search(lower))
    is_non_india = bool(NON_INDIA_LOC_RE.search(lower))
    loc_says_remote = "remote" in lower

    # If city explicitly lies outside India (e.g. San Francisco, Belgrade) and is Hybrid/Onsite, reject even if remote_flag=True.
    if is_india:
        mode = "Hybrid" if "hybrid" in lower or wp_low == "hybrid" else ("Remote" if (remote_flag or loc_says_remote or wp_low == "remote") else "Onsite")
        eligible = True
    elif is_non_india and not is_global:
        return loc, ("Hybrid" if "hybrid" in lower or wp_low == "hybrid" else "Onsite"), False
    elif wp_low in ("hybrid", "onsite") and loc and not loc_says_remote and not is_global:
        return loc, wp_low.title(), False
    else:
        truly_remote = wp_low == "remote" or loc_says_remote or is_global or (remote_flag and not loc)
        eligible = bool(truly_remote and not is_non_india and "us only" not in lower and "united states only" not in lower and "eu only" not in lower)
        mode = "Remote" if truly_remote else "Onsite"

    clean_loc = loc or ("Remote (Global / India Eligible)" if mode == "Remote" else "India")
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
        clean_loc, mode, eligible = infer_india_location_and_mode(raw_loc, remote_flag=True)
        if not eligible:
            continue
        org = str(job.get("company_name") or "Remote Startup").strip()
        posted = _parse_iso_date(job.get("publication_date"))
        out.append(
            _make_live_row(org, title, {"category": "Private Tech", "domain": "Remote Tech"}, clean_loc, mode, posted, apply_url, "Remotive")
        )
    return out


def fetch_smartrecruiters_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?country=in&limit=100")
    out: list[dict[str, str]] = []
    for job in (data.get("content", []) if isinstance(data, dict) else []):
        title = str(job.get("name") or "").strip()
        job_id = str(job.get("id") or "").strip()
        if not title or not job_id or not INTERN_TITLE_RE.search(title) or _SENIOR_EXCLUDE_RE.search(title):
            continue
        loc_obj = job.get("location") or {}
        city = str(loc_obj.get("city") or "").strip()
        country = str(loc_obj.get("country") or "").strip()
        raw_loc = ", ".join(p for p in (city, "India" if country.lower() == "in" else country) if p) or "India"
        loc, mode, eligible = infer_india_location_and_mode(raw_loc, remote_flag=bool(loc_obj.get("remote")))
        if not eligible:
            continue
        url = f"https://jobs.smartrecruiters.com/{slug}/{job_id}"
        posted = _parse_iso_date(job.get("releasedDate"))
        out.append(_make_live_row(org, title, board, loc, mode, posted, url, "SmartRecruiters"))
    return out


def fetch_workable_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://apply.workable.com/api/v1/widget/accounts/{slug}")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        url = str(job.get("url") or job.get("application_url") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title) or _SENIOR_EXCLUDE_RE.search(title):
            continue
        city = str(job.get("city") or "").strip()
        country = str(job.get("country") or "").strip()
        raw_loc = ", ".join(p for p in (city, country) if p) or "India"
        loc, mode, eligible = infer_india_location_and_mode(raw_loc, remote_flag=bool(job.get("telecommuting")))
        if not eligible:
            continue
        posted = _parse_iso_date(job.get("published_on"))
        out.append(_make_live_row(org, title, board, loc, mode, posted, url, "Workable"))
    return out


def fetch_recruitee_board(board: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    data = fetch_fn(f"https://{slug}.recruitee.com/api/offers")
    out: list[dict[str, str]] = []
    for job in (data.get("offers", []) if isinstance(data, dict) else []):
        title = str(job.get("title") or "").strip()
        url = str(job.get("careers_url") or job.get("careers_apply_url") or "").strip()
        if not title or not url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title) or _SENIOR_EXCLUDE_RE.search(title):
            continue
        raw_loc = str(job.get("location") or job.get("city") or "").strip()
        loc, mode, eligible = infer_india_location_and_mode(raw_loc, remote_flag=bool(job.get("remote")))
        if not eligible:
            continue
        posted = _parse_iso_date(job.get("published_at") or job.get("created_at"))
        out.append(_make_live_row(org, title, board, loc, mode, posted, url, "Recruitee"))
    return out


def fetch_simplify_india(url: str, fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    data = fetch_fn(url)
    out: list[dict[str, str]] = []
    for item in (data if isinstance(data, list) else []):
        if not isinstance(item, dict) or not item.get("active") or item.get("is_visible") is False:
            continue
        title = str(item.get("title") or "").strip()
        apply_url = str(item.get("url") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")) or not INTERN_TITLE_RE.search(title):
            continue
        apply_url = re.sub(r"/application\?embed=true$", "", apply_url)
        locs = [str(l) for l in (item.get("locations") or [])]
        india_locs = [l for l in locs if INDIA_LOC_RE.search(l)]
        if not india_locs:
            continue
        raw_loc = india_locs[0]
        loc, mode, eligible = infer_india_location_and_mode(raw_loc)
        if not eligible:
            continue
        org = str(item.get("company_name") or "Tech Company").strip()
        posted = _parse_iso_date(item.get("date_posted"))
        out.append(
            _make_live_row(org, title, {"category": "Private Tech", "domain": "Software / AI / Engineering"}, loc, mode, posted, apply_url, "SimplifyJobs")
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
        ("smartrecruiters_boards", fetch_smartrecruiters_board),
        ("workable_boards", fetch_workable_board),
        ("recruitee_boards", fetch_recruitee_board),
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

    simp = cfg.get("simplify_jobs") or {}
    if simp.get("enabled") and simp.get("url"):
        try:
            rows.extend(fetch_simplify_india(simp["url"], fetch_fn=fetch_fn))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError, OSError) as exc:
            errors.append(f"simplify_jobs: {exc}")

    # Filter out stale ATS postings (> STALE_ATS_DAYS) and cap per-company spam (prioritizing tech/product over HR)
    today_dt = datetime.now(timezone.utc).date()
    fresh_rows: list[dict[str, str]] = []
    for r in rows:
        m = re.search(r"Posted\s+(\d{4}-\d{2}-\d{2})", r.get("Perks", ""))
        if m:
            try:
                pdate = datetime.strptime(m.group(1), "%Y-%m-%d").date()
                if (today_dt - pdate).days > STALE_ATS_DAYS:
                    continue
            except ValueError:
                pass
        fresh_rows.append(r)

    # Sort so non-HR roles come first before applying per-org cap
    fresh_rows.sort(key=lambda r: (1 if re.search(r"talent acquisition|recruit|hr\b", r.get("Program/Role", ""), re.I) else 0))
    org_counts: dict[str, int] = {}
    capped_rows: list[dict[str, str]] = []
    for r in fresh_rows:
        org_k = r.get("Organization", "").strip().lower()
        if org_counts.get(org_k, 0) >= MAX_PER_ORG_ATS:
            continue
        org_counts[org_k] = org_counts.get(org_k, 0) + 1
        capped_rows.append(r)

    return {"rows": capped_rows, "errors": errors, "fetched_total": len(capped_rows)}
