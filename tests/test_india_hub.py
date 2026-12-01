import tempfile
import unittest
from datetime import date
from pathlib import Path

import filter_india
import issue_ingest
import notify_webhooks
import sync_india_live
import updater


class TestIndiaInternshipsHub(unittest.TestCase):
    def test_open_window_month_parser_and_status(self) -> None:
        self.assertEqual(updater.parse_open_months("Feb - Mar"), [2, 3])
        self.assertEqual(updater.parse_open_months("Oct - Mar"), [1, 2, 3, 10, 11, 12])
        self.assertEqual(updater.parse_open_months("Year-Round"), list(range(1, 13)))

        row = {"Open Window": "Feb - Mar", "Deadline": "Seasonal"}
        self.assertEqual(updater.compute_status(row, today=date(2026, 2, 15)), "Open Now")
        self.assertEqual(updater.compute_status(row, today=date(2026, 6, 15)), "Seasonal Window")

    def test_dataset_coverage_across_all_categories(self) -> None:
        rows = [updater.normalize_row(r) for r in updater.load_csv(updater.CSV_PATH)]
        cats = {r["Category"] for r in rows}
        for expected in (
            "Government & PSU",
            "IIT / IISc / NIT Research",
            "IIM & Management",
            "Law & Public Policy",
            "Design & Product",
            "Student Programs & Fellowships",
            "Private Tech",
            "Finance & Consulting",
        ):
            self.assertIn(expected, cats)
        self.assertGreaterEqual(len(rows), 75)
        self.assertEqual(len(cats), 8)
        for r in rows:
            self.assertTrue(r["Application Link"].startswith(("http://", "https://")), f"Bad URL on {r}")
            self.assertNotIn("MLH Fellowship", r["Program/Role"])
            self.assertNotEqual(r["Application Link"].rstrip("/"), "https://unstop.com")

        iit_feb = filter_india.filter_opportunities(category="IIT", month="Feb", paid_only=True)
        self.assertGreaterEqual(len(iit_feb), 5)

        iit_dec = filter_india.filter_opportunities(category="IIT", month="Dec")
        self.assertGreaterEqual(len(iit_dec), 5)
        self.assertTrue(any("Winter" in r["Program/Role"] for r in iit_dec))

    def test_live_india_ats_filtering_mocked(self) -> None:
        def fake_fetch(url: str):
            if "greenhouse" in url:
                return {
                    "jobs": [
                        {
                            "title": "Software Engineering Intern",
                            "absolute_url": "https://boards.greenhouse.io/groww/jobs/1",
                            "location": {"name": "Bengaluru, India"},
                            "updated_at": "2026-11-28T00:00:00Z",
                        },
                        {
                            "title": "Software Engineering Intern",
                            "absolute_url": "https://boards.greenhouse.io/groww/jobs/2",
                            "location": {"name": "San Francisco, US Only"},
                            "updated_at": "2026-11-28T00:00:00Z",
                        },
                        {
                            "title": "Senior Staff Accountant",
                            "absolute_url": "https://boards.greenhouse.io/groww/jobs/3",
                            "location": {"name": "Bengaluru, India"},
                        },
                    ]
                }
            return []

        gh = sync_india_live.fetch_greenhouse_board(
            {"slug": "groww", "organization": "Groww", "category": "Private Tech", "domain": "Fintech"},
            fetch_fn=fake_fetch,
        )
        self.assertEqual(len(gh), 1)
        self.assertEqual(gh[0]["Location"], "Bengaluru, India")
        self.assertEqual(gh[0]["Source"], "Greenhouse")

    def test_strict_india_and_remote_location_filter(self) -> None:
        self.assertFalse(sync_india_live.infer_india_location_and_mode("San Francisco, California", remote_flag=True, workplace_type="Hybrid")[2])
        self.assertFalse(sync_india_live.infer_india_location_and_mode("Belgrade", remote_flag=True, workplace_type="Hybrid")[2])
        self.assertFalse(sync_india_live.infer_india_location_and_mode("sf", remote_flag=False, workplace_type="OnSite")[2])
        self.assertFalse(sync_india_live.infer_india_location_and_mode("Remote - North America", remote_flag=True)[2])
        self.assertTrue(sync_india_live.infer_india_location_and_mode("Remote (Worldwide)", remote_flag=True)[2])
        self.assertEqual(sync_india_live.infer_india_location_and_mode("Bengaluru, India", workplace_type="Hybrid"), ("Bengaluru, India", "Hybrid", True))

    def test_ics_rss_templates_and_webhook_digest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            csv_p = tmp_dir / "India_Internships.csv"
            ics_p = tmp_dir / "internships.ics"
            rss_p = tmp_dir / "feed.xml"
            sample = (
                "### Organization / Institute / Ministry\nIIT Patna\n\n"
                "### Program / Internship Name\nSummer Research Internship\n\n"
                "### Category\nIIT / IISc / NIT Research\n\n"
                "### Domain / Field\nAI & CSE\n\n"
                "### Location\nPatna\n\n"
                "### Mode\nOnsite\n\n"
                "### Typical Open Window / Months\nMar - Apr\n\n"
                "### Stipend / Perks\nINR 10000/month\n\n"
                "### Official Application Link (https://...)\nhttps://www.iitp.ac.in\n"
            )
            added = issue_ingest.ingest_submission(sample, csv_path=csv_p)
            self.assertEqual(added["Organization"], "IIT Patna")

            with self.assertRaises(ValueError):
                issue_ingest.ingest_submission(sample, csv_path=csv_p)

            updater.generate_ics_calendar([added], ics_path=ics_p, year=2026)
            self.assertIn("DTSTART;VALUE=DATE:20260301", ics_p.read_text(encoding="utf-8"))

            rolling_row = {**added, "Status": "Rolling"}
            updater.generate_rss_feed([rolling_row], rss_path=rss_p)
            rss_txt = rss_p.read_text(encoding="utf-8")
            self.assertIn('<rss version="2.0">', rss_txt)
            self.assertIn("IIT Patna", rss_txt)

            digest = notify_webhooks.build_digest_message(
                {"as_of_date": "2026-11-28", "total": 1, "paid_count": 1, "opportunities": [rolling_row]}
            )
            self.assertIn("IIT Patna", digest)

            self.assertGreaterEqual(len(updater._load_templates()), 4)
            self.assertGreaterEqual(len(updater._load_optional_json(updater.FACULTY_PATH)), 5)
            self.assertGreaterEqual(len(updater._load_optional_json(updater.PREP_PATH)), 5)

    def test_smartrecruiters_and_simplify_india_connectors(self) -> None:
        def fake_sr(url: str):
            return {
                "content": [
                    {
                        "id": "12345",
                        "name": "Software Engineering Intern",
                        "location": {"city": "Bengaluru", "country": "in", "remote": False},
                        "releasedDate": "2026-11-29T00:00:00Z",
                    },
                    {
                        "id": "99999",
                        "name": "Senior Manager - Trainee Program",
                        "location": {"city": "Bengaluru", "country": "in", "remote": False},
                    },
                ]
            }

        sr_rows = sync_india_live.fetch_smartrecruiters_board(
            {"slug": "Visa", "organization": "Visa", "category": "Private Tech", "domain": "Payments"},
            fetch_fn=fake_sr,
        )
        self.assertEqual(len(sr_rows), 1)
        self.assertEqual(sr_rows[0]["Application Link"], "https://jobs.smartrecruiters.com/Visa/12345")
        self.assertEqual(sr_rows[0]["Source"], "SmartRecruiters")

        def fake_simp(url: str):
            return [
                {
                    "active": True,
                    "is_visible": True,
                    "company_name": "Collinear AI",
                    "title": "Research Scientist Intern",
                    "locations": ["Bengaluru, Karnataka, India"],
                    "url": "https://jobs.ashbyhq.com/collinear-ai/abc/application?embed=true",
                    "date_posted": 1764000000,
                },
                {
                    "active": True,
                    "is_visible": True,
                    "company_name": "US Corp",
                    "title": "Software Intern",
                    "locations": ["Indianapolis, IN"],
                    "url": "https://example.com/us-only",
                },
            ]

        simp_rows = sync_india_live.fetch_simplify_india("https://example.com/listings.json", fetch_fn=fake_simp)
        self.assertEqual(len(simp_rows), 1)
        self.assertEqual(simp_rows[0]["Organization"], "Collinear AI")
        self.assertEqual(simp_rows[0]["Application Link"], "https://jobs.ashbyhq.com/collinear-ai/abc")
        self.assertEqual(simp_rows[0]["Source"], "SimplifyJobs")

    def test_workable_and_recruitee_connectors(self) -> None:
        wk_rows = sync_india_live.fetch_workable_board(
            {"slug": "acme", "organization": "Acme", "category": "Private Tech", "domain": "SaaS"},
            fetch_fn=lambda _: {
                "jobs": [
                    {
                        "title": "Backend Engineering Intern",
                        "url": "https://apply.workable.com/acme/j/123/",
                        "city": "Bengaluru",
                        "country": "India",
                        "telecommuting": False,
                        "published_on": "2026-11-30",
                    },
                    {
                        "title": "Software Intern",
                        "url": "https://apply.workable.com/acme/j/456/",
                        "city": "Berlin",
                        "country": "Germany",
                        "telecommuting": False,
                    },
                ]
            },
        )
        self.assertEqual(len(wk_rows), 1)
        self.assertEqual(wk_rows[0]["Source"], "Workable")

        rc_rows = sync_india_live.fetch_recruitee_board(
            {"slug": "beta", "organization": "Beta", "category": "Private Tech", "domain": "AI"},
            fetch_fn=lambda _: {
                "offers": [
                    {
                        "title": "ML Research Intern",
                        "careers_url": "https://beta.recruitee.com/o/ml-intern",
                        "location": "Remote (Worldwide)",
                        "remote": True,
                        "created_at": "2026-11-30T00:00:00Z",
                    }
                ]
            },
        )
        self.assertEqual(len(rc_rows), 1)
        self.assertEqual(rc_rows[0]["Source"], "Recruitee")

    def test_jsonschema_validation_passes(self) -> None:
        import validate_hub
        validate_hub.validate_all(updater.REPO_ROOT)


if __name__ == "__main__":
    unittest.main()
