# India Internships & Student Programs Hub

![India Internships Hub Banner](assets/india_hub_banner.svg)

A centralized, **auto-updating open-source hub** covering **Government & PSU Schemes, IIT/IISc/NIT Research Fellowships, IIM & Management Assistantships, Global Student Programs (India-Eligible), Private Tech Startups/MNCs, Finance & Core Engineering** — built with zero pip dependencies.

<!-- LIVE_STATS:START -->
_Last auto-sync: `2026-11-28T17:09:10Z` • **73 Opportunities Tracked** • **67 Paid / Funded** • **32 Open / Rolling Right Now**_
<!-- LIVE_STATS:END -->

---

## Coverage by Category

<!-- CATEGORY_BREAKDOWN:START -->
| Category | Programs Tracked | Highlights |
|---|---:|---|
| **Government & PSU** | 13 | PM Internship, AICTE/TULIP, MeitY, NITI Aayog, RBI, ISRO, DRDO, BARC, SEBI, MEA |
| **IIT / IISc / NIT Research** | 17 | IIT Delhi SRFP, IIT Madras SFP, IITK SURGE, IITR SPARK, IISc, IAS-INSA-NASI, TIFR |
| **IIM & Management** | 6 | IIM Ahmedabad/Bangalore/Calcutta/Indore/Kozhikode RAs & NSRCEL, ISB Hyderabad |
| **Student Programs & Fellowships** | 10 | GSoC, LFX, Outreachy, MLH, C4GT, Amazon ML School, Flipkart GRiD, Campus Experts |
| **Private Tech** | 22 | Google India, Microsoft, NVIDIA, Adobe, Atlassian, Razorpay, Groww + Live ATS Feeds |
| **Finance & Consulting** | 5 | Goldman Sachs, JPMorgan CFG, D.E. Shaw, BCG/Bain/McKinsey, Tata Steel / L&T |
<!-- CATEGORY_BREAKDOWN:END -->

---

## Key Features Inside This Repo

1. **Auto-Updated Live ATS Sync (`sync_india_live.py` + GitHub Actions Every 6 Hours):**
   - Pulls live India-eligible internships across **Razorpay, Groww, PhonePe, Postman, BrowserStack, Chargebee, CRED, Meesho, Paytm, Google/Stripe/Databricks/GitLab/Canonical/Remotive** via public no-auth ATS feeds (`Greenhouse`, `Lever`, `Ashby`, `Remotive`).
2. **12-Month Seasonal Calendar & `.ics` Deadline Reminders (`assets/internships.ics`):**
   - Never miss tight Feb–Mar **IIT SRFP / SURGE / SPARK / IAS / ISRO / DRDO** windows—import [assets/internships.ics](assets/internships.ics) straight into Google Calendar or Apple Calendar.
3. **Interactive Web Portal (`index.html`):**
   - Filter by Category, Month (`Jan–Dec`), Stipend (`Paid Only`), Mode (`Remote`, `Hybrid`, `Onsite`), and Eligibility.
   - **Application Tracker & IIT/Govt Paperwork Checklist** (Resume, SOP, Transcripts, Institute NOC, LOR) persisted locally in your browser.
   - **Cold-Email & SOP Generator** specifically tuned for **IIT/IISc Professors, IIM Faculty RAs, and Startup Founders**.
4. **Community Issue Submissions (`.github/ISSUE_TEMPLATE/submit_internship.yml`):**
   - Submit new Government circulars, IIT department portals, or company links via GitHub Issues—auto-validated and merged cleanly.
5. **CLI Eligibility Filter (`filter_india.py`) & AI Agent Skill (`skills/india-internships-finder/SKILL.md`).**

---

## Quick Start

### Web Studio (Zero Code)
Double-click `start_hub.bat` on Windows or visit GitHub Pages (`https://hemant2ai.github.io/India-Internships-Hub/`).

### CLI Usage
```bash
# Sync live ATS openings + regenerate JSON, README tables & .ics calendar
python updater.py

# Find paid IIT/IISc internships opening in February
python filter_india.py --category IIT --month Feb --paid-only

# Run unit tests
python -m unittest discover -s tests -v
```

---

## Master Directory (Auto-Updated)

<!-- LIVE_TABLE:START -->
| Category | Organization | Program / Role | Open Window | Stipend | Status | Apply |
|---|---|---|---|---|---|---|
| `Government & PSU` | **Ministry of Corporate Affairs (Govt of India)** | PM Internship Scheme | Oct - Mar | INR 5000/month + INR 6000 Grant | `Rolling` | [Official Portal](https://pminternship.mca.gov.in) |
| `Government & PSU` | **AICTE & Ministry of Education** | AICTE National Internship Portal & TULIP | Year-Round | Varies (INR 0 - 25000/month) | `Rolling` | [Official Portal](https://internship.aicte-india.org) |
| `Government & PSU` | **MeitY (Govt of India)** | Digital India Internship Scheme | Apr - Jun | INR 10000/month | `Seasonal Window` | [Official Portal](https://intern.meity.gov.in) |
| `Government & PSU` | **NITI Aayog** | NITI Aayog Internship Scheme | 1st-10th Every Month | Unpaid | `Rolling` | [Official Portal](https://www.niti.gov.in/internship) |
| `Government & PSU` | **Reserve Bank of India (RBI)** | RBI Summer Placement & Research Internship | Oct - Dec | INR 20000 - 45000/month | `Open Now` | [Official Portal](https://opportunities.rbi.org.in) |
| `Government & PSU` | **ISRO (Department of Space)** | ISRO Student Internship & Project Trainee Scheme | Feb - Apr & Oct | Unpaid / Stipend varies by Center | `Seasonal Window` | [Official Portal](https://www.isro.gov.in) |
| `Government & PSU` | **DRDO (Defence R&D)** | DRDO Summer Research Internship | Feb - Apr | Varies by Lab (Up to INR 5000/mo) | `Seasonal Window` | [Official Portal](https://www.drdo.gov.in) |
| `Government & PSU` | **BARC (Bhabha Atomic Research Centre)** | BARC Practical Training & Student Project | Jan - Mar | Unpaid | `Seasonal Window` | [Official Portal](https://www.barc.gov.in) |
| `Government & PSU` | **CSIR India** | CSIR Summer Research Training Program (SRTP) | Mar - May | Stipend / Certificate Varies | `Seasonal Window` | [Official Portal](https://www.csir.res.in) |
| `Government & PSU` | **Ministry of External Affairs (MEA)** | MEA Internship Programme | Year-Round (2 Terms) | INR 10000/month + Airfare Support | `Seasonal Window` | [Official Portal](https://internship.mea.gov.in) |
| `Government & PSU` | **SEBI (Securities & Exchange Board of India)** | SEBI Internship Programme | Rolling Terms | INR 25000 - 30000/month | `Seasonal Window` | [Official Portal](https://www.sebi.gov.in) |
| `Government & PSU` | **DPIIT (Ministry of Commerce & Industry)** | DPIIT Internship Scheme | Mgmt | Econ) | `Rolling` | Rolling |
| `Government & PSU` | **National Informatics Centre (NIC)** | NIC Summer Internship | Mar - May | INR 10000/month | `Seasonal Window` | [Official Portal](https://www.nic.in) |
| `Student Programs & Fellowships` | **C4GT (Code for GovTech)** | Code for GovTech Dedicated Mentoring Program | Apr - Jun | INR 100000 Total Stipend (~2 months) | `Seasonal Window` | [Official Portal](https://www.codeforgovtech.in) |
| `IIT / IISc / NIT Research` | **IIT Delhi** | Summer Research Fellowship Programme (SRFP) | Feb - Mar | INR 500/week + Free Hostel + AC Travel | `Seasonal Window` | [Official Portal](https://srfp.iitd.ac.in/srf/login.php) |
| `IIT / IISc / NIT Research` | **IIT Madras** | Summer Fellowship Programme (SFP) | Feb - Mar | INR 6000/month (Typical) | `Seasonal Window` | [Official Portal](https://ssp.iitm.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Kanpur** | SURGE (Students-Undergraduate Research Grant) | Jan - Feb | INR 12500 - 15000 Total + Award | `Seasonal Window` | [Official Portal](https://surge.iitk.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Roorkee** | SPARK Summer Internship Programme | Feb - Mar | INR 2500/week | `Seasonal Window` | [Official Portal](https://spark.iitr.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Bombay** | IIT Bombay Summer Research & E-Yantra (eYSI) | Jan - Apr | Stipend / Competition Award Varies | `Seasonal Window` | [Official Portal](https://www.iitb.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Kharagpur** | GRISHMA & Departmental Summer Internships | Feb - Apr | Lab/Faculty Funded Varies | `Seasonal Window` | [Official Portal](http://www.iitkgp.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Guwahati** | IITG Summer Research Internship | Feb - Mar | Hostel + Lab Access (Dept Stipend Varies) | `Seasonal Window` | [Official Portal](https://www.iitg.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Hyderabad** | SURE (Summer Undergraduate Research Exposure) | Feb - Mar | INR 15000 Total Fellowship | `Seasonal Window` | [Official Portal](https://www.iith.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Gandhinagar** | SRIP (Summer Research Internship Program) | Feb - Mar | INR 2000/week | `Seasonal Window` | [Official Portal](https://sites.iitgn.ac.in/srip) |
| `IIT / IISc / NIT Research` | **IIT (BHU) Varanasi** | IIT BHU Summer Research Internship | Feb - Apr | Varies by Funded Project | `Seasonal Window` | [Official Portal](https://www.iitbhu.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Indore** | IIT Indore Summer Internship Programme | Mar - Apr | Varies by Faculty Grant | `Seasonal Window` | [Official Portal](https://www.iiti.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Ropar & IIT Mandi** | Summer Research Internships (Joint/Dept) | Mar - Apr | Hostel / Stipend Varies | `Seasonal Window` | [Official Portal](https://www.iitrpr.ac.in) |
| `IIT / IISc / NIT Research` | **IISc Bangalore** | IISc Summer Fellowship & CeNSE / CSA Internships | Feb - Mar | INR 5000/month + Hostel & Travel | `Seasonal Window` | [Official Portal](https://iisc.ac.in) |
| `IIT / IISc / NIT Research` | **IAS-INSA-NASI** | Science Academies Summer Research Fellowship | Oct - Nov | Travel + Fellowship Support | `Open Now` | [Official Portal](https://webjapps.ias.ac.in/fellowship2026) |
| `IIT / IISc / NIT Research` | **IIIT Hyderabad** | SRFP & R&D Summer Internship (CVIT/LTRC) | Feb - Apr | INR 10000 - 20000/month (Lab Varies) | `Seasonal Window` | [Official Portal](https://www.iiit.ac.in) |
| `IIT / IISc / NIT Research` | **NIT Trichy & NIT Surathkal** | NIT Summer Research Internships | Mar - Apr | Certificate / Project Stipend Varies | `Seasonal Window` | [Official Portal](https://www.nitt.edu) |
| `IIT / IISc / NIT Research` | **TIFR (Tata Institute of Fundamental Research)** | VSRP (Visiting Students Research Programme) | Jan - Mar | INR 7000/month + Return Train Fare + Hostel | `Seasonal Window` | [Official Portal](https://www.tifr.res.in) |
| `IIM & Management` | **IIM Ahmedabad** | IIMA Summer Research Assistantship & Faculty RAs | Rolling / Spring | INR 25000 - 45000/month (RA Roles) | `Seasonal Window` | [Official Portal](https://www.iima.ac.in) |
| `IIM & Management` | **IIM Bangalore** | IIMB NSRCEL Startup & Faculty Research Internships | Jan - Apr & Rolling | INR 15000 - 40000/month | `Seasonal Window` | [Official Portal](https://www.iimb.ac.in) |
| `IIM & Management` | **IIM Calcutta** | IIMC Financial Research & Lab Internships | Rolling / Spring | INR 20000 - 40000/month | `Seasonal Window` | [Official Portal](https://www.iimcal.ac.in) |
| `IIM & Management` | **IIM Kozhikode & IIM Lucknow** | IIMK / IIML Research & Summer Internships | Feb - Apr | Varies by Project Grant | `Seasonal Window` | [Official Portal](https://www.iimk.ac.in) |
| `IIM & Management` | **IIM Indore & IIM Udaipur** | Research Assistantship & IPM Summer Programs | Rolling | INR 15000 - 30000/month | `Seasonal Window` | [Official Portal](https://www.iimidr.ac.in) |
| `IIM & Management` | **ISB Hyderabad** | ISB Research Fellowship & Pre-Doctoral RA | Dec - Mar | INR 40000 - 65000/month | `Seasonal Window` | [Official Portal](https://www.isb.edu) |
| `Student Programs & Fellowships` | **Google** | Google Summer of Code (GSoC) | Mar - Apr | USD 1500 - 3000 (India PPP Adjusted) | `Seasonal Window` | [Official Portal](https://summerofcode.withgoogle.com) |
| `Student Programs & Fellowships` | **Linux Foundation** | LFX Mentorship Program | 3 Cohorts/Yr (Feb/Jun/Sep) | USD 3000 (India Stipend Tier) | `Seasonal Window` | [Official Portal](https://lfx.linuxfoundation.org/tools/mentorship) |
| `Student Programs & Fellowships` | **Software Freedom Conservancy** | Outreachy Internship | Feb & Aug Cohorts | USD 7000 Total (3 Months) | `Seasonal Window` | [Official Portal](https://www.outreachy.org) |
| `Student Programs & Fellowships` | **Major League Hacking** | MLH Fellowship (Software / Production Engg) | Spring / Summer / Fall | Up to USD 5000 Need-Based Stipend | `Rolling` | GitHub & Solana |
| `Student Programs & Fellowships` | **Amazon India** | Amazon ML Summer School | Jun - Aug | Free Bootcamp + PPO/Intern Test Pathway | `Seasonal Window` | [Official Portal](https://www.amazon.science) |
| `Student Programs & Fellowships` | **Flipkart** | Flipkart GRiD Campus Challenge | Jul - Sep | INR 100000+/month Internships + Prizes | `Seasonal Window` | [Official Portal](https://unstop.com) |
| `Student Programs & Fellowships` | **GitHub** | GitHub Campus Experts | Feb & Aug | GitHub Swag + Conference Funding + Network | `Seasonal Window` | [Official Portal](https://education.github.com/experts) |
| `Student Programs & Fellowships` | **Postman** | Postman Student Expert & Leader | Year-Round | Digital Badge + Swag + Event Sponsorships | `Rolling` | [Official Portal](https://www.postman.com/student-program) |
| `Student Programs & Fellowships` | **Summer of Bitcoin** | Summer of Bitcoin Global Internship | Jan - Mar | USD 3000 (BTC Stipend) | `Seasonal Window` | [Official Portal](https://www.summerofbitcoin.org) |
| `Private Tech` | **Google India** | STEP Internship / Software Engineering Intern / Girl Hackathon | Aug - Nov & Jan | INR 100000 - 125000/month + Relocation | `Open Now` | [Official Portal](https://www.google.com/about/careers/applications/students) |
| `Private Tech` | **Microsoft India** | Microsoft Explore / Software Engineer Intern | Aug - Nov | INR 100000 - 125000/month | `Open Now` | [Official Portal](https://careers.microsoft.com/students) |
| `Private Tech` | **Adobe India** | Adobe Research Intern & SheCodes | Sep - Jan | INR 100000/month | `Open Now` | [Official Portal](https://careers.adobe.com) |
| `Private Tech` | **NVIDIA India** | NVIDIA Hardware & Deep Learning Intern | Aug - Feb | INR 75000 - 110000/month | `Open Now` | [Official Portal](https://www.nvidia.com/en-in/about-nvidia/careers/university-recruiting) |
| `Private Tech` | **Qualcomm & Texas Instruments India** | Hardware / Embedded / VLSI Summer Intern | Aug - Jan | INR 45000 - 75000/month | `Open Now` | [Official Portal](https://www.qualcomm.com/company/careers/students) |
| `Private Tech` | **Atlassian India** | Atlassian Software Engineering Intern | Aug - Oct | INR 130000/month (Typical) | `Seasonal Window` | [Official Portal](https://www.atlassian.com/company/careers/students) |
| `Private Tech` | **Zerodha & Razorpay India** | Zerodha Tech / Razorpay FTX Internship | Year-Round | INR 40000 - 75000/month | `Rolling` | [Official Portal](https://razorpay.com/jobs) |
| `Finance & Consulting` | **Goldman Sachs India** | Summer Analyst & Engineering Campus Hiring | Aug - Nov | INR 100000 - 150000/month | `Open Now` | [Official Portal](https://www.goldmansachs.com/careers/students) |
| `Finance & Consulting` | **JPMorgan Chase India** | Code for Good & Software Engineer Program (SEP) | Jan - Mar (CFG) | INR 75000+/month | `Seasonal Window` | [Official Portal](https://careers.jpmorgan.com/global/en/students/programs) |
| `Finance & Consulting` | **DE Shaw & Tower Research India** | Quant / Systems Developer Intern | Aug - Nov | INR 150000 - 250000/month | `Open Now` | [Official Portal](https://www.deshawindia.com/careers) |
| `Finance & Consulting` | **Tata Steel / L&T / Reliance** | Core Engineering Graduate & Summer Trainee | Jan - Apr | INR 15000 - 35000/month | `Seasonal Window` | [Official Portal](https://www.tatasteel.com/careers) |
| `Finance & Consulting` | **BCG / Bain / McKinsey India** | Summer Associate / Junior Consulting Intern | Aug - Nov | INR 120000 - 200000/month | `Open Now` | [Official Portal](https://careers.bcg.com/students) |
| `Private Tech` | **Groww** | Content - Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://job-boards.eu.greenhouse.io/groww/jobs/5049076101) |
| `Private Tech` | **Rubrik** | ENG Project/ Program - Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://www.rubrik.com/company/careers/departments/job.8166514?gh_jid=8166514) |
| `Private Tech` | **Rubrik** | Product Management Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://www.rubrik.com/company/careers/departments/job.8345283?gh_jid=8345283) |
| `Private Tech` | **Rubrik** | Software Engineer (CPD) - Winter Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://www.rubrik.com/company/careers/departments/job.8166537?gh_jid=8166537) |
| `Private Tech` | **Rubrik** | Software Engineer (UI) - Winter Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://www.rubrik.com/company/careers/departments/job.8413157?gh_jid=8413157) |
| `Private Tech` | **Paytm** | Intern - Talent Acquisition | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/426a6834-1397-4e65-94af-69874c790805) |
| `Private Tech` | **Paytm** | Intern- HR Onboarding | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/0ecd9d93-e4f3-4dd0-a22e-852fec9b6e02) |
| `Private Tech` | **Paytm** | Intern-Talent Acquisition | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/9d497980-2032-440c-8bac-63fb53938acc) |
| `Private Tech` | **Paytm** | Learning Experience Design Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/c8886602-f1b7-4c08-b181-f4d36b2d0e80) |
| `Private Tech` | **Paytm** | Talent  Acquisition Internship | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/c6b86cd8-7f07-4469-992b-8968ed92739e) |
| `Private Tech` | **Paytm** | Talent Acquisition Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/6d7551f7-34c3-46a2-a4e4-18b29f15338c) |
| `Private Tech` | **Paytm** | Talent Acquisition Intern - Bangalore | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/88e8b698-8f03-4e09-9581-168f831fb3af) |
| `Private Tech` | **Paytm** | Talent Acquisition Intern - IT Recruitment | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/95eadc2b-27bf-40fe-b6e6-93aaeadd08f7) |
| `Private Tech` | **Paytm** | Talent Acquisition Intern- Product  hiring | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.lever.co/paytm/088a2cf3-101d-4ce8-91a7-880551d9cfd1) |
| `Private Tech` | **Perplexity** | Internship - Search Backend Infra Engineer | Live Opening | Paid (Company Standard) | `Rolling` | [Official Portal](https://jobs.ashbyhq.com/Perplexity/be94e89b-89d5-4f2a-a58b-7929c8d97f92) |
<!-- LIVE_TABLE:END -->
