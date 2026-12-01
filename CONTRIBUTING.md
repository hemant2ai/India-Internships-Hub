# Contributing to India-Internships-Hub

Thank you for helping keep Indian internship & fellowship data accurate!

## Data Quality Rules
1. **One row per organization:** Never merge multiple institutes or companies into one row (e.g., do not write `IIT Ropar & IIT Mandi` — give each institute its own row and official URL).
2. **Authentic official URLs only:** Link directly to the `.ac.in`, `.gov.in`, `.nic.in`, `.org`, or company ATS/university portal page — never generic aggregator links like `unstop.com`.
3. **India-eligible / India-located:** Live ATS feeds are strictly filtered to India locations or truly worldwide-remote roles. International fellowships abroad must be explicitly labeled with their country location.
4. **`Last Verified` date:** Every entry must carry an ISO `YYYY-MM-DD` `Last Verified` date.

## How to Contribute
- **No-code (1-click):**
  - [Suggest a new verified internship](../../issues/new?template=submit_internship.yml)
  - [Report a broken link, stale stipend, or wrong deadline](../../issues/new?template=report_correction.yml)
- **Pull Request:**
  1. Edit `India_Internships.csv`, `sources.json`, `data/faculty_portals.json`, or `data/selection_prep.json`.
  2. Install validation dependencies and rebuild:
     ```bash
     pip install -r requirements.txt
     python updater.py --no-sync
     python validate_hub.py
     python -m unittest discover -s tests -v
     ```
  3. Open a PR against `main`. CI automatically runs unit tests, `jsonschema` validation, and link checks.
