import tempfile
import unittest
from datetime import date
from pathlib import Path

import filter_india
import issue_ingest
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
            "Student Programs & Fellowships",
            "Private Tech",
            "Finance & Consulting",
        ):
            self.assertIn(expected, cats)
        self.assertGreaterEqual(len(rows), 50)

        # CLI filter check
        iit_feb = filter_india.filter_opportunities(category="IIT", month="Feb", paid_only=True)
        self.assertGreaterEqual(len(iit_feb), 5)

    def test_live_india_ats_filtering_mocked(self) -> None:
        def fake_fetch(url: str):
            if "greenhouse" in url:
                return {
                    "jobs": [
                        {
                            "title": "Software Engineering Intern",
                            "absolute_url": "https://boards.greenhouse.io/razorpay/jobs/1",
                            "location": {"name": "Bengaluru, India"},
                            "updated_at": "2026-11-28T00:00:00Z",
                        },
                        {
                            "title": "Software Engineering Intern",
                            "absolute_url": "https://boards.greenhouse.io/razorpay/jobs/2",
                            "location": {"name": "San Francisco, US Only"},
                            "updated_at": "2026-11-28T00:00:00Z",
                        },
                        {
                            "title": "Senior Staff Accountant",
                            "absolute_url": "https://boards.greenhouse.io/razorpay/jobs/3",
                            "location": {"name": "Bengaluru, India"},
                        },
                    ]
                }
            return []

        gh = sync_india_live.fetch_greenhouse_board(
            {"slug": "razorpay", "organization": "Razorpay", "category": "Private Tech", "domain": "Fintech"},
            fetch_fn=fake_fetch,
        )
        self.assertEqual(len(gh), 1)
        self.assertEqual(gh[0]["Location"], "Bengaluru, India")
        self.assertEqual(gh[0]["Source"], "Greenhouse")

    def test_ics_calendar_and_issue_ingestion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            csv_p = tmp_dir / "India_Internships.csv"
            ics_p = tmp_dir / "internships.ics"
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
            ics_txt = ics_p.read_text(encoding="utf-8")
            self.assertIn("BEGIN:VCALENDAR", ics_txt)
            self.assertIn("DTSTART;VALUE=DATE:20260301", ics_txt)
            self.assertIn("IIT Patna", ics_txt)


if __name__ == "__main__":
    unittest.main()
