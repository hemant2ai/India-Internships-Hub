---
name: india-internships-finder
description: Find Indian Government, IIT/IISc/NIT, IIM, Student Program (GSoC, LFX, C4GT, Flipkart GRiD), and live Private Tech internships; generate professor cold emails/SOPs; and export deadline calendars.
---

# India Internships & Student Programs Finder Skill

Use this skill when helping students in India discover internships, research fellowships, or student programs across Government, IITs, IIMs, or tech companies.

## Commands
1. **Filter matching opportunities:**
   ```bash
   python filter_india.py --category "IIT" --month Feb --paid-only
   python filter_india.py --category "Government" --search ISRO
   python filter_india.py --mode Remote --paid-only
   ```
2. **Sync live India-eligible ATS openings & rebuild `.ics` deadline calendar:**
   ```bash
   python updater.py
   ```
3. **Offline rebuild without hitting external ATS APIs:**
   ```bash
   python updater.py --no-sync
   ```
