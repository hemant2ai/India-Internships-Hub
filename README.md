# India Internships & Student Programs Hub

![India Internships Hub Banner](assets/india_hub_banner.svg)

A centralized, **auto-updating open-source hub** covering **Government & PSU Schemes, IIT/IISc/NIT Research Fellowships, IIM & Management Assistantships, Global Student Programs (India-Eligible), Private Tech Startups/MNCs, Finance & Core Engineering** — built with zero pip dependencies.

<!-- LIVE_STATS:START -->
_Last auto-sync: `2026-12-01T18:04:18Z` • **157 Opportunities Tracked** • **137 Paid / Funded** • **58 Open / Rolling Right Now**_
<!-- LIVE_STATS:END -->

---

## Coverage by Category

<!-- CATEGORY_BREAKDOWN:START -->
| Category | Programs Tracked | Highlights |
|---|---:|---|
| **Government & PSU** | 19 | PM Internship, AICTE/TULIP, MeitY, NITI Aayog, RBI, ISRO, DRDO, BARC, SEBI, MEA, NIC |
| **IIT / IISc / NIT Research** | 47 | All Major IITs (SRFP/SFP/SURGE/SPARK/SURE/SRIP), IISc, IISERs, IIITs, IAS-INSA-NASI, TIFR, ISI/CMI |
| **IIM & Management** | 13 | IIM A/B/C/K/L/I/Shillong/Ranchi/Trichy RAs & NSRCEL, XLRI, MDI, ISB Hyderabad |
| **Law & Public Policy** | 8 | Supreme Court, CCI, NHRC, Law Commission, PRS LAMP Fellowship |
| **Design & Product** | 5 | IDC IIT Bombay, NID Ahmedabad, Flipkart/Razorpay APM Programs |
| **Student Programs & Fellowships** | 21 | GSoC, LFX, Outreachy, C4GT, Amazon ML School, Flipkart GRiD, Campus Experts, Uber HackTag |
| **Private Tech** | 28 | Google India, Microsoft, NVIDIA, Adobe, Atlassian, Zerodha, Razorpay + Live ATS Feeds |
| **Finance & Consulting** | 16 | Goldman Sachs, JPMorgan CFG, D.E. Shaw, Morgan Stanley, BCG/Bain/McKinsey, Tata Steel / L&T / ITC |
<!-- CATEGORY_BREAKDOWN:END -->

---

## Key Features Inside This Repo

Read the step-by-step student guide in **[TUTORIAL.md](TUTORIAL.md)**.

1. **Auto-Updated Live ATS Sync (`sync_india_live.py` + GitHub Actions Every 6 Hours):**
   - Pulls live India-eligible internships across Groww, InMobi, Druva, Rubrik, Databricks, Stripe, Cloudflare, Zscaler, GitLab, Canonical, MongoDB, Datadog, Figma, CRED, Meesho, Paytm, Visa, Mastercard, SAP, Bosch, Collinear AI, Pramaana Labs, Certa & more via public no-auth feeds (`Greenhouse`, `Lever`, `Ashby`, `SmartRecruiters`, `SimplifyJobs`, `Workable`, `Recruitee`, `Remotive`).
2. **RSS Feed (`assets/feed.xml`), Discord/Telegram Alerts (`notify_webhooks.py`) & `.ics` Calendar (`assets/internships.ics`):**
   - Campus placement clubs can subscribe to [assets/feed.xml](assets/feed.xml) or broadcast digests via `notify_webhooks.py`, while students import [assets/internships.ics](assets/internships.ics) straight into Google/Apple Calendar.
3. **Interactive Web Portal (`index.html`):**
   - **Quick Filters & Google Fallback:** Filter by `Winter`, `Summer`, `India Locations Only`, `Open / Rolling Now`, `Direct Apply Jobs`, plus a 1-click **`Google ↗`** fallback search on every listing in case an institute updates its URL.
   - **12-Month Deadlines Calendar:** Filter seasonal windows by month, category, and season (Winter Sep–Dec vs. Summer Jan–May) alongside Rolling/Year-Round counts.
   - **"Am I Eligible?" Student Wizard:** Filter by Degree, Current Year, and CGPA Band.
   - **Selection Syllabus & Direct Faculty Email Directory:** Verified 2026 CGPA cutoffs (SPARK, SRFP, IITM SFP), fee cautions, and faculty directories across 13+ IITs, IISc, IIIT-H & IIMs.
   - **International Fellowships & Multilateral Orgs:** Mitacs Globalink, DAAD WISE, CERN, ETH Zurich, EPFL, Charpak, OIST, KAUST, UN, World Bank, UNESCO, IMF & ADB.
   - **Student Templates Vault ([templates/](templates/)):** Ready-to-use College NOC Letter, IIT/IISc Professor Cold Email, 500-word Research SOP & GSoC/C4GT Proposal templates.
   - **Application Tracker & Paperwork Checklist** persisted locally in your browser.
4. **Community Issue Submissions (`.github/ISSUE_TEMPLATE/submit_internship.yml`) + `--check-links` Health Audit.**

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
| `Government & PSU` | **Ministry of Corporate Affairs (Govt of India)** | PM Internship Scheme | Oct - Mar | INR 5000/month + INR 6000 Grant | `Rolling` | [Program Portal](https://pminternship.mca.gov.in) |
| `Government & PSU` | **AICTE & Ministry of Education** | AICTE National Internship Portal & TULIP | Year-Round | Varies (INR 0 - 25000/month) | `Rolling` | [Program Portal](https://internship.aicte-india.org) |
| `Government & PSU` | **MeitY (Govt of India)** | Digital India Internship Scheme | Apr - Jun | INR 10000/month | `Seasonal Window` | [Program Portal](https://intern.meity.gov.in) |
| `Government & PSU` | **NITI Aayog** | NITI Aayog Internship Scheme | 1st-10th Every Month | Unpaid | `Rolling` | [Program Portal](https://www.niti.gov.in/internship) |
| `Government & PSU` | **Reserve Bank of India (RBI)** | RBI Summer Placement & Research Internship | Oct - Dec | INR 20000 - 45000/month | `Open Now` | [Program Portal](https://opportunities.rbi.org.in) |
| `Government & PSU` | **ISRO (Department of Space)** | ISRO Student Internship & Project Trainee Scheme | Feb - Apr & Oct | Unpaid / Stipend varies by Center | `Seasonal Window` | [Program Portal](https://www.isro.gov.in) |
| `Government & PSU` | **DRDO (Defence R&D)** | DRDO Summer Research Internship | Feb - Apr | Varies by Lab (Up to INR 5000/mo) | `Seasonal Window` | [Program Portal](https://www.drdo.gov.in/labs-establishments) |
| `Government & PSU` | **BARC (Bhabha Atomic Research Centre)** | BARC Practical Training & Student Project | Jan - Mar | Unpaid | `Seasonal Window` | [Program Portal](https://www.barc.gov.in/student/) |
| `Government & PSU` | **CSIR India** | CSIR Summer Research Training Program (SRTP) | Mar - May | Stipend / Certificate Varies | `Seasonal Window` | [Program Portal](https://www.csir.res.in) |
| `Government & PSU` | **Ministry of External Affairs (MEA)** | MEA Internship Programme | Year-Round (2 Terms) | INR 10000/month + Airfare Support | `Seasonal Window` | [Program Portal](https://internship.mea.gov.in) |
| `Government & PSU` | **SEBI (Securities & Exchange Board of India)** | SEBI Internship Programme | Rolling Terms | INR 25000 - 30000/month | `Seasonal Window` | [Program Portal](https://www.sebi.gov.in) |
| `Government & PSU` | **DPIIT (Ministry of Commerce & Industry)** | DPIIT Internship Scheme | Year-Round (Monthly) | INR 10000/month | `Rolling` | [Program Portal](https://dpiit.gov.in) |
| `Government & PSU` | **National Informatics Centre (NIC)** | NIC Summer Internship | Mar - May | INR 10000/month | `Seasonal Window` | [Program Portal](https://www.nic.in) |
| `Government & PSU` | **CERT-In & CDAC** | Cyber Security & Supercomputing Student Training | Mar - May | Varies by Lab / Certificate | `Seasonal Window` | [Program Portal](https://www.cdac.in) |
| `Government & PSU` | **Ministry of Finance (DEA)** | Department of Economic Affairs Internship | Year-Round | INR 10000 - 20000/month | `Rolling` | [Program Portal](https://dea.gov.in) |
| `Government & PSU` | **Bureau of Indian Standards (BIS)** | BIS Standardization & Testing Internship | Mar - Jun | Certificate + Lab Stipend Varies | `Seasonal Window` | [Program Portal](https://www.bis.gov.in) |
| `IIT / IISc / NIT Research` | **IIT Delhi** | Summer Research Fellowship Programme (SRFP) | Feb - Apr | INR 2,000/week + Free Hostel + AC Travel | `Seasonal Window` | [Program Portal](https://srfp.iitd.ac.in/srf/login.php) |
| `IIT / IISc / NIT Research` | **IIT Madras** | Summer Fellowship Programme (SFP) | Feb - Mar | INR 15,000/month (Updated 2025) | `Seasonal Window` | [Program Portal](https://ssp.iitm.ac.in/summer-fellowship-registration) |
| `IIT / IISc / NIT Research` | **IIT Kanpur** | SURGE (Students-Undergraduate Research Grant) | Jan - Feb | INR 12500 - 15000 Total + Award | `Seasonal Window` | [Program Portal](https://surge.iitk.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Roorkee** | SPARK Summer Internship Programme | Jan - Mar | INR 2500/week | `Seasonal Window` | [Program Portal](https://spark.iitr.ac.in) |
| `IIT / IISc / NIT Research` | **IIT Bombay** | IIT Bombay Summer Research & E-Yantra (eYSI) | Jan - Apr | Stipend / Competition Award Varies | `Seasonal Window` | [Program Portal](https://eysip.e-yantra.org) |
| `IIT / IISc / NIT Research` | **IIT Kharagpur** | GRISHMA & Departmental Summer Internships | Feb - Apr | Lab/Faculty Funded Varies | `Seasonal Window` | [Program Portal](https://kriti.iitkgp.ac.in/programs/GRISHMA) |
| `IIT / IISc / NIT Research` | **IIT Guwahati** | IITG Summer Research Internship | Feb - Mar | Hostel + Lab Access (Dept Stipend Varies) | `Seasonal Window` | [Program Portal](https://iitg.ac.in/intern/) |
| `IIT / IISc / NIT Research` | **IIT Hyderabad** | SURE (Summer Undergraduate Research Exposure) | Feb - Mar | INR 15000 Total Fellowship | `Seasonal Window` | [Program Portal](https://iith.ac.in/research/SURE/) |
| `IIT / IISc / NIT Research` | **IIT Gandhinagar** | SRIP (Summer Research Internship Program) | Feb - Mar | INR 2000/week | `Seasonal Window` | [Program Portal](https://srip.iitgn.ac.in/info/) |
| `IIT / IISc / NIT Research` | **IIT (BHU) Varanasi** | IIT BHU Summer Research Internship | Feb - Apr | Varies by Funded Project | `Seasonal Window` | [Program Portal](https://placement.iitbhu.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Indore** | IIT Indore Summer Internship Programme | Mar - Apr | Varies by Faculty Grant | `Seasonal Window` | [Program Portal](https://www.iiti.ac.in/page/internships) |
| `IIT / IISc / NIT Research` | **IIT Ropar** | Summer Research Internships (Joint/Dept) | Mar - Apr | Hostel / Stipend Varies | `Seasonal Window` | [Program Portal](https://www.iitrpr.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Mandi** | Summer Research Internships (Joint/Dept) | Mar - Apr | Hostel / Stipend Varies | `Seasonal Window` | [Program Portal](https://www.iitmandi.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Patna** | Summer Research & AI Lab Internships | Mar - Apr | Hostel + Project Grant Varies | `Seasonal Window` | [Program Portal](https://iciitp.com/index.php/career/) |
| `IIT / IISc / NIT Research` | **IIT Jodhpur** | Summer Research & AI Lab Internships | Mar - Apr | Hostel + Project Grant Varies | `Seasonal Window` | [Program Portal](https://iitj.ac.in/suraj/en/apply) |
| `IIT / IISc / NIT Research` | **IIT (ISM) Dhanbad** | Summer Research Internship Scheme | Feb - Apr | Hostel / Lab Access (Stipend Varies) | `Seasonal Window` | [Program Portal](https://www.iitism.ac.in/~cdc/) |
| `IIT / IISc / NIT Research` | **IIT Tirupati** | Summer Research Internship Scheme | Feb - Apr | Hostel / Lab Access (Stipend Varies) | `Seasonal Window` | [Program Portal](https://www.iittp.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Bhilai** | Summer Undergraduate Research Fellowship | Mar - Apr | INR 5000/month (Typical) | `Seasonal Window` | [Program Portal](https://www.iitbhilai.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Palakkad** | Summer Undergraduate Research Fellowship | Mar - Apr | INR 5000/month (Typical) | `Seasonal Window` | [Program Portal](https://iitpkd.ac.in/) |
| `IIT / IISc / NIT Research` | **IISc Bangalore** | IISc Summer Fellowship & CeNSE / CSA Internships | Feb - Mar | INR 5000/month + Hostel & Travel | `Seasonal Window` | [Program Portal](https://www.csa.iisc.ac.in/event/narendra-summer-internship/) |
| `IIT / IISc / NIT Research` | **IAS-INSA-NASI** | Science Academies Summer Research Fellowship | Oct - Nov | Travel + Fellowship Support | `Seasonal Window` | [Program Portal](https://webjapps.ias.ac.in/fellowship2026) |
| `IIT / IISc / NIT Research` | **IISER Pune** | Summer Student Research Programme (SSRP) | Feb - Mar | INR 5000/month (Typical) + Hostel | `Seasonal Window` | [Program Portal](https://www.iiserpune.ac.in/) |
| `IIT / IISc / NIT Research` | **IISER Kolkata** | Summer Student Research Programme (SSRP) | Feb - Mar | INR 5000/month (Typical) + Hostel | `Seasonal Window` | [Program Portal](https://www.iiserkol.ac.in/) |
| `IIT / IISc / NIT Research` | **IISER Bhopal** | Summer Research Internship Program | Feb - Mar | Hostel + Project Stipend Varies | `Seasonal Window` | [Program Portal](https://www.iiserb.ac.in/) |
| `IIT / IISc / NIT Research` | **IISER Mohali** | Summer Research Internship Program | Feb - Mar | Hostel + Project Stipend Varies | `Seasonal Window` | [Program Portal](https://www.iisermohali.ac.in/) |
| `IIT / IISc / NIT Research` | **IIIT Hyderabad** | SRFP & R&D Summer Internship (CVIT/LTRC) | Feb - Apr | INR 10000 - 20000/month (Lab Varies) | `Seasonal Window` | [Program Portal](https://www.iiit.ac.in/people/faculty) |
| `IIT / IISc / NIT Research` | **IIIT Delhi** | Summer Research Internship (SRIP) | Feb - Apr | INR 5000 - 15000/month (Lab Varies) | `Seasonal Window` | [Program Portal](https://www.iiitd.edu.in/internship/) |
| `IIT / IISc / NIT Research` | **IIIT Bangalore** | Summer Research Internship (SRIP) | Feb - Apr | INR 5000 - 15000/month (Lab Varies) | `Seasonal Window` | [Program Portal](https://www.iiitb.ac.in/) |
| `IIT / IISc / NIT Research` | **ISI Kolkata** | Summer Internship in Stats / Math / CS | Feb - Mar | Travel + Hostel / Fellowship Varies | `Seasonal Window` | [Program Portal](https://www.isical.ac.in/) |
| `IIT / IISc / NIT Research` | **CMI Chennai** | Summer Internship in Stats / Math / CS | Feb - Mar | Travel + Hostel / Fellowship Varies | `Seasonal Window` | [Program Portal](https://www.cmi.ac.in/) |
| `IIT / IISc / NIT Research` | **NIT Trichy** | NIT Summer Research Internships | Mar - Apr | Certificate / Project Stipend Varies | `Seasonal Window` | [Program Portal](https://www.nitt.edu/home/academics/internship/) |
| `IIT / IISc / NIT Research` | **NIT Surathkal** | NIT Summer Research Internships | Mar - Apr | Certificate / Project Stipend Varies | `Seasonal Window` | [Program Portal](https://www.nitk.ac.in/) |
| `IIT / IISc / NIT Research` | **TIFR (Tata Institute of Fundamental Research)** | VSRP (Visiting Students Research Programme) | Jan - Mar | INR 7000/month + Return Train Fare + Hostel | `Seasonal Window` | [Program Portal](https://vsrp.ncra.tifr.res.in/) |
| `IIM & Management` | **IIM Ahmedabad** | IIMA Summer Research Assistantship & Faculty RAs | Rolling / Spring | INR 25000 - 45000/month (RA Roles) | `Rolling` | [Program Portal](https://www.iima.ac.in/faculty-research) |
| `IIM & Management` | **IIM Bangalore** | IIMB NSRCEL Startup & Faculty Research Internships | Jan - Apr & Rolling | INR 15000 - 40000/month | `Rolling` | [Program Portal](https://www.iimb.ac.in/job-opportunities) |
| `IIM & Management` | **IIM Calcutta** | IIMC Financial Research & Lab Internships | Rolling / Spring | INR 20000 - 40000/month | `Rolling` | [Program Portal](https://www.iimcal.ac.in) |
| `IIM & Management` | **IIM Kozhikode** | IIMK / IIML Research & Summer Internships | Feb - Apr | Varies by Project Grant | `Seasonal Window` | [Program Portal](https://webapps.iimk.ac.in/jobportal/) |
| `IIM & Management` | **IIM Lucknow** | IIMK / IIML Research & Summer Internships | Feb - Apr | Varies by Project Grant | `Seasonal Window` | [Program Portal](https://www.iiml.ac.in/) |
| `IIM & Management` | **IIM Indore** | Research Assistantship & IPM Summer Programs | Rolling | INR 15000 - 30000/month | `Rolling` | [Program Portal](https://www.iimidr.ac.in/) |
| `IIM & Management` | **IIM Udaipur** | Research Assistantship & IPM Summer Programs | Rolling | INR 15000 - 30000/month | `Rolling` | [Program Portal](https://www.iimu.ac.in/) |
| `IIM & Management` | **IIM Shillong** | IIM Research Associate & Management Internships | Jan - Apr | INR 15000 - 25000/month | `Seasonal Window` | [Program Portal](https://www.iimshillong.ac.in/) |
| `IIM & Management` | **IIM Ranchi** | IIM Research Associate & Management Internships | Jan - Apr | INR 15000 - 25000/month | `Seasonal Window` | [Program Portal](https://iimranchi.ac.in/) |
| `IIM & Management` | **IIM Trichy** | IIM Research Associate & Management Internships | Jan - Apr | INR 15000 - 25000/month | `Seasonal Window` | [Program Portal](https://www.iimtrichy.ac.in/) |
| `IIM & Management` | **XLRI Jamshedpur** | Research Assistantship & Policy Lab Internships | Rolling | INR 15000 - 30000/month | `Rolling` | [Program Portal](https://xlri.ac.in/) |
| `IIM & Management` | **MDI Gurgaon** | Research Assistantship & Policy Lab Internships | Rolling | INR 15000 - 30000/month | `Rolling` | [Program Portal](https://www.mdi.ac.in/) |
| `IIM & Management` | **ISB Hyderabad** | ISB Research Fellowship & Pre-Doctoral RA | Dec - Mar | INR 40000 - 65000/month | `Open Now` | [Program Portal](https://www.isb.edu/en/research-faculty/academic-openings.html) |
| `Law & Public Policy` | **Supreme Court of India** | CRP Legal Research Internship Scheme | Year-Round / Spring | INR 20000 - 80000/month (Clerk Role) | `Seasonal Window` | [Program Portal](https://www.sci.gov.in/centre-for-research-and-planning/) |
| `Law & Public Policy` | **Competition Commission of India (CCI)** | CCI Internship Programme | Monthly Terms | Unpaid / Honorarium Varies | `Rolling` | [Program Portal](https://www.cci.gov.in) |
| `Law & Public Policy` | **National Human Rights Commission (NHRC)** | NHRC Summer & Winter Internship Programme | Apr - Jun & Nov - Dec | INR 2000/month + Certificate | `Open Now` | [Program Portal](https://nhrc.nic.in) |
| `Law & Public Policy` | **PRS Legislative Research** | LAMP Fellowship (Legislative Assistant to MP) | Feb - Mar | INR 25000/month | `Seasonal Window` | [Program Portal](https://prsindia.org/lamp) |
| `Law & Public Policy` | **Law Commission of India** | Law Commission Internship Programme | Summer (May-Jun) & Winter | Unpaid | `Seasonal Window` | [Program Portal](https://lawcommissionofindia.nic.in/programmes/) |
| `Design & Product` | **IDC IIT Bombay** | IDC Summer Design Internship & Portfolio Track | Feb - Apr | Stipend Varies by Studio/Project | `Seasonal Window` | [Program Portal](https://www.ircc.iitb.ac.in/IRCC-Webpage/IITBInternship/) |
| `Design & Product` | **NID Ahmedabad** | Design Research & Product Design Internships | Feb - Apr | Varies by Faculty Lab | `Seasonal Window` | [Program Portal](https://industryinterface.nid.edu/) |
| `Design & Product` | **IISc CPDM** | Design Research & Product Design Internships | Feb - Apr | Varies by Faculty Lab | `Seasonal Window` | [Program Portal](https://cpdm.iisc.ac.in/) |
| `Design & Product` | **Flipkart** | Associate Product Manager (APM) Internships | Aug - Nov | INR 75000 - 100000/month | `Seasonal Window` | [Program Portal](https://www.flipkartcareers.com/#!/joblist) |
| `Design & Product` | **Razorpay** | Associate Product Manager (APM) Internships | Aug - Nov | INR 75000 - 100000/month | `Seasonal Window` | [Program Portal](https://razorpay.com/jobs/) |
| `Student Programs & Fellowships` | **Google** | Google Summer of Code (GSoC) | Mar - Apr | USD 1500 - 3000 (India PPP Adjusted) | `Seasonal Window` | [Program Portal](https://summerofcode.withgoogle.com) |
| `Student Programs & Fellowships` | **Linux Foundation** | LFX Mentorship Program | 3 Cohorts/Yr (Feb/Jun/Sep) | USD 3000 (India Stipend Tier) | `Seasonal Window` | [Program Portal](https://lfx.linuxfoundation.org/tools/mentorship) |
| `Student Programs & Fellowships` | **Software Freedom Conservancy** | Outreachy Internship | Feb & Aug Cohorts | USD 7000 Total (3 Months) | `Seasonal Window` | [Program Portal](https://www.outreachy.org) |
| `Student Programs & Fellowships` | **C4GT (Code for GovTech)** | Code for GovTech Dedicated Mentoring Program | Apr - Jun | INR 100000 Total Stipend (~2 months) | `Seasonal Window` | [Program Portal](https://www.codeforgovtech.in) |
| `Student Programs & Fellowships` | **Amazon India** | Amazon ML Summer School | Jun - Aug | Free Bootcamp + PPO/Intern Test Pathway | `Seasonal Window` | [Program Portal](https://amazonmlsummerschoolindia.splashthat.com) |
| `Student Programs & Fellowships` | **Flipkart** | Flipkart GRiD Campus Challenge | Jul - Sep | INR 100000+/month Internships + Prizes | `Seasonal Window` | [Program Portal](https://www.flipkartcareers.com/#!/joblist) |
| `Student Programs & Fellowships` | **GitHub** | GitHub Campus Experts | Feb & Aug | GitHub Swag + Conference Funding + Network | `Seasonal Window` | [Program Portal](https://education.github.com/experts) |
| `Student Programs & Fellowships` | **Postman** | Postman Student Expert & Leader | Year-Round | Digital Badge + Swag + Event Sponsorships | `Rolling` | [Program Portal](https://www.postman.com/student-program) |
| `Student Programs & Fellowships` | **Summer of Bitcoin** | Summer of Bitcoin Global Internship | Jan - Mar | USD 3000 (BTC Stipend) | `Seasonal Window` | [Program Portal](https://www.summerofbitcoin.org) |
| `Student Programs & Fellowships` | **Uber India** | Uber HackTag & She++ Campus Program | Jan - Mar | INR 125000 - 150000/month (Interns) | `Seasonal Window` | [Program Portal](https://www.uber.com/in/en/careers/teams/university) |
| `Student Programs & Fellowships` | **Myntra** | HackerRamp & Walmart Sparkplug Challenge | Jul - Sep | INR 80000 - 120000/month Internships | `Seasonal Window` | [Program Portal](https://careers.myntra.com/) |
| `Student Programs & Fellowships` | **Walmart Global Tech India** | HackerRamp & Walmart Sparkplug Challenge | Jul - Sep | INR 80000 - 120000/month Internships | `Seasonal Window` | [Program Portal](https://careers.walmart.com/technology) |
| `Private Tech` | **Google India** | STEP Internship / Software Engineering Intern / Girl Hackathon | Aug - Nov & Jan | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.google.com/about/careers/applications/students) |
| `Private Tech` | **Microsoft India** | Microsoft Explore / Software Engineer Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://careers.microsoft.com/students) |
| `Private Tech` | **Adobe India** | Adobe Research Intern & SheCodes | Sep - Jan | Paid (Verify Exact Stipend on Official Portal) | `Open Now` | [Program Portal](https://www.adobe.com/in/careers/university.html) |
| `Private Tech` | **NVIDIA India** | NVIDIA Hardware & Deep Learning Intern | Aug - Feb | INR 75000 - 110000/month | `Open Now` | [Program Portal](https://www.nvidia.com/en-us/careers/university-recruiting/) |
| `Private Tech` | **Qualcomm India** | Hardware / Embedded / VLSI Summer Intern | Jul (Summer/6m) & Mar (11m) | Paid (Verify on Official Portal) | `Seasonal Window` | [Program Portal](https://www.qualcomm.com/company/careers/students/india) |
| `Private Tech` | **Texas Instruments India** | Hardware / Embedded / VLSI Summer Intern | Year-Round (Filter: Bengaluru + Interns) | Paid (Verify on Official Portal) | `Rolling` | [Program Portal](https://careers.ti.com/) |
| `Private Tech` | **Atlassian India** | Atlassian Software Engineering Intern | Aug - Oct | INR 130000/month (Typical) | `Seasonal Window` | [Program Portal](https://www.atlassian.com/company/careers/students) |
| `Private Tech` | **Zerodha** | Zerodha Tech / Razorpay FTX Internship | Year-Round | INR 40000 - 75000/month | `Rolling` | [Program Portal](https://zerodha.com/careers/) |
| `Private Tech` | **Razorpay** | Zerodha Tech / Razorpay FTX Internship | Year-Round | INR 40000 - 75000/month | `Rolling` | [Program Portal](https://razorpay.com/jobs/) |
| `Private Tech` | **Sprinklr India** | Product Engineering Summer Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.sprinklr.com/careers/) |
| `Private Tech` | **Intuit India** | Product Engineering Summer Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.intuit.com/careers/programs/university/) |
| `Finance & Consulting` | **Goldman Sachs India** | Summer Analyst & Engineering Campus Hiring | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.goldmansachs.com/careers/students) |
| `Finance & Consulting` | **JPMorgan Chase India** | Code for Good & Software Engineer Program (SEP) | Jan - Mar (CFG) | INR 75000+/month | `Seasonal Window` | [Program Portal](https://careers.jpmorgan.com/global/en/students/programs) |
| `Finance & Consulting` | **D.E. Shaw India** | Quant / Systems Developer Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.deshawindia.com/careers) |
| `Finance & Consulting` | **Tower Research Capital India** | Quant / Systems Developer Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.tower-research.com/open-positions/) |
| `Finance & Consulting` | **Morgan Stanley India** | Technology & Risk Summer Analyst | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.morganstanley.com/people-calendar/students-graduates) |
| `Finance & Consulting` | **American Express India** | Technology & Risk Summer Analyst | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.americanexpress.com/en-us/careers/students-and-graduates/) |
| `Finance & Consulting` | **Tata Steel** | Core Engineering Graduate & Summer Trainee | Jan - Apr | INR 15000 - 35000/month | `Seasonal Window` | [Program Portal](https://www.tatasteel.com/careers/) |
| `Finance & Consulting` | **Larsen & Toubro (L&T)** | Core Engineering Graduate & Summer Trainee | Jan - Apr | INR 15000 - 35000/month | `Seasonal Window` | [Program Portal](https://www.larsentoubro.com/corporate/careers/) |
| `Finance & Consulting` | **Reliance Industries** | Core Engineering Graduate & Summer Trainee | Jan - Apr | INR 15000 - 35000/month | `Seasonal Window` | [Program Portal](https://careers.ril.com/) |
| `Finance & Consulting` | **BCG India** | Summer Associate / Junior Consulting Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://careers.bcg.com/students) |
| `Finance & Consulting` | **Bain & Company India** | Summer Associate / Junior Consulting Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.bain.com/careers/roles/) |
| `Finance & Consulting` | **McKinsey & Company India** | Summer Associate / Junior Consulting Intern | Aug - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.mckinsey.com/careers/students) |
| `Finance & Consulting` | **ITC Limited** | ITC Interrobang & KITES Summer Internship | Sep - Nov | Paid (Verify Exact Stipend on Official Portal) | `Seasonal Window` | [Program Portal](https://www.itcportal.com/careers) |
| `Student Programs & Fellowships` | **Mitacs (Canada)** | Mitacs Globalink Research Internship (India Eligible) | Jul - Sep | Fully Funded (Airfare + Housing + Stipend) | `Seasonal Window` | [Program Portal](https://www.mitacs.ca/our-programs/globalink-research-internship-students/) |
| `Student Programs & Fellowships` | **DAAD (Germany)** | DAAD WISE (Working Internships in Science & Engineering) | Sep - Nov | EUR 934/month + Travel Subsidy | `Seasonal Window` | [Program Portal](https://www.daad.de/en/) |
| `Student Programs & Fellowships` | **CERN (Switzerland)** | CERN Summer Student Programme | Oct - Jan | CHF 90/day + Travel Allowance | `Open Now` | [Program Portal](https://careers.cern/summer) |
| `Student Programs & Fellowships` | **ETH Zurich** | ETH Zurich Summer Research Fellowship (CS / Math) | Nov - Dec | CHF 1,750/month + Travel & Housing | `Open Now` | [Program Portal](https://inf.ethz.ch/studies/summer-research-fellowship.html) |
| `Student Programs & Fellowships` | **EPFL (Switzerland)** | EPFL Summer Research Program (Life Sciences) | Nov - Jan | CHF 3,600 (2 Months) + Housing & Travel | `Open Now` | [Program Portal](https://www.epfl.ch/schools/sv/education/summer-research-program/) |
| `Student Programs & Fellowships` | **Campus France / Embassy of France** | Charpak Lab Scholarship (Summer Research in France) | Jan - Feb | EUR 860/month + Visa Fee Waiver | `Seasonal Window` | [Program Portal](https://www.inde.campusfrance.org/charpak-lab-scholarship) |
| `Student Programs & Fellowships` | **OIST (Japan)** | OIST Research Internship Program | Feb - Apr & Sep - Oct | JPY 2,400/day + Airfare & Housing | `Seasonal Window` | [Program Portal](https://admissions.oist.jp/oist-research-internship-program-description) |
| `Student Programs & Fellowships` | **KAUST (Saudi Arabia)** | KAUST Visiting Student Research Program (VSRP) | Year-Round | USD 1,000/month + Airfare & Housing | `Rolling` | [Program Portal](https://vsrp.kaust.edu.sa/) |
| `Law & Public Policy` | **United Nations (UN)** | UN Secretariat & Agency Internship Programme | Year-Round | Unpaid (UN Secretariat) / Varies by Agency | `Rolling` | [Program Portal](https://careers.un.org/) |
| `Finance & Consulting` | **World Bank Group** | World Bank Group Internship Program | Dec - Jan & Sep - Oct | Paid Hourly + Travel Allowance | `Open Now` | [Program Portal](https://www.worldbank.org/en/about/careers/programs-and-internships) |
| `Law & Public Policy` | **UNESCO** | UNESCO Internship Programme (HQ & New Delhi) | Year-Round | Unpaid (Academic Credit / Certificate) | `Rolling` | [Program Portal](https://careers.unesco.org/) |
| `Finance & Consulting` | **International Monetary Fund (IMF)** | IMF Fund Internship Program (FIP) | Dec - Jan | Paid Competitive Salary + Airfare & Housing | `Open Now` | [Program Portal](https://www.imf.org/en/About/Recruitment) |
| `Finance & Consulting` | **Asian Development Bank (ADB)** | ADB Internship Program | Jan - Feb & Jul - Aug | Paid Daily Stipend + Airfare | `Seasonal Window` | [Program Portal](https://www.adb.org/work-with-us/careers) |
| `IIT / IISc / NIT Research` | **IIT Bombay (FOSSEE)** | FOSSEE Winter & Summer Open-Source Internship | Oct - Dec & Feb - Mar | Paid Fellowship / Certificate | `Open Now` | [Program Portal](https://fossee.in/) |
| `IIT / IISc / NIT Research` | **IIT Kanpur** | IITK-RISE (Winter / Virtual Research Internship) | Sep - Nov | Varies / Mentored Research | `Seasonal Window` | [Program Portal](https://www.iitk.ac.in/oir/iitk-rise) |
| `IIT / IISc / NIT Research` | **IIT Roorkee** | E&ICT Academy Winter Training & Internship | Oct - Dec | Project-Based / Training | `Open Now` | [Program Portal](https://eict.iitr.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Delhi** | GIPEDI Winter & Summer Research Internship | Oct - Dec & Mar - Apr | Varies / Mentored Project | `Open Now` | [Program Portal](https://gipedi.iitd.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Ropar** | iHub-AWaDH & sAIDE Winter / Summer Research Internship | Oct - Dec & Feb - Apr | Paid Fellowship / Varies | `Open Now` | [Program Portal](https://www.ihub-awadh.in/) |
| `IIT / IISc / NIT Research` | **IIT Mandi** | CCE Winter Technical & Research Internship | Oct - Dec | Project-Based / Certificate | `Open Now` | [Program Portal](https://cce.iitmandi.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Guwahati** | IITG Winter & Summer Departmental Research Internship | Oct - Dec & Feb - Apr | Varies by Department / Project | `Open Now` | [Program Portal](https://oes.iitg.ac.in/inp/) |
| `Government & PSU` | **Invest India** | Invest India Internship Programme | Year-Round | Paid / Certificate | `Rolling` | [Program Portal](https://www.investindia.gov.in/careers) |
| `Government & PSU` | **IDRBT (RBI Institute)** | IDRBT Summer & Winter Internship (ISIP) | Oct - Dec & Feb - Apr | Paid / Research Project | `Open Now` | [Program Portal](https://www.idrbt.ac.in/) |
| `Government & PSU` | **ISRO - IIRS Dehradun** | IIRS External Student Research Internship | Oct - Dec & Feb - Apr | Unpaid / Project Certificate | `Open Now` | [Program Portal](https://www.iirs.gov.in/content/external-student-internship) |
| `Law & Public Policy` | **NIDM (Ministry of Home Affairs)** | NIDM Disaster Management Internship Programme | Year-Round | Certificate / Exposure | `Rolling` | [Program Portal](https://nidm.gov.in/) |
| `Student Programs & Fellowships` | **SBI Foundation** | SBI Youth for India Fellowship | Feb - May | INR 16,000/month + INR 90,000 Readjustment | `Seasonal Window` | [Program Portal](https://youthforindia.org/) |
| `IIT / IISc / NIT Research` | **IISc Bangalore (CeNSE)** | CeNSE Winter & Summer Nano-Science Internship | Oct - Dec & Feb - Mar | Varies / Project Fellowship | `Open Now` | [Program Portal](https://cense.iisc.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Jodhpur** | SURAJ (Summer Undergraduate Research at IIT Jodhpur) | Jan - Feb | Paid Fellowship / Varies | `Seasonal Window` | [Program Portal](https://iitj.ac.in/suraj/en/apply) |
| `IIT / IISc / NIT Research` | **IIT Bhubaneswar** | Winter & Summer Research Internship Portal | Oct - Nov & Mar - Apr | Varies / Hostel Support | `Seasonal Window` | [Program Portal](https://webapps.iitbbs.ac.in/internship-application/index.php) |
| `IIT / IISc / NIT Research` | **IIT Kharagpur** | CSE External Summer Internship (othinterns) | Feb - Apr | Varies / Mentored Research | `Seasonal Window` | [Program Portal](https://cse.iitkgp.ac.in/othinterns) |
| `IIT / IISc / NIT Research` | **IIT Bombay** | Research Internship Awards (IRCC — 4-6 Months) | Aug - Sep | INR 15,000/month | `Seasonal Window` | [Program Portal](https://www.ircc.iitb.ac.in/IRCC-Webpage/IITBInternship/) |
| `IIT / IISc / NIT Research` | **IIT Goa** | SURF (Summer Undergraduate Research Fellowship) | Feb - Mar | Paid Fellowship / Varies | `Seasonal Window` | [Program Portal](https://iitgoa.ac.in/) |
| `IIT / IISc / NIT Research` | **IIT Jammu** | Summer & Winter Departmental Research Internships | Oct - Nov & Feb - Apr | Varies by Project | `Seasonal Window` | [Program Portal](https://www.iitjammu.ac.in/) |
| `Private Tech` | **Groww** | Content - Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://job-boards.eu.greenhouse.io/groww/jobs/5049076101) |
| `Private Tech` | **Rubrik** | Product Management Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://www.rubrik.com/company/careers/departments/job.8345283?gh_jid=8345283) |
| `Private Tech` | **Rubrik** | Software Engineer (UI) - Winter Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://www.rubrik.com/company/careers/departments/job.8413157?gh_jid=8413157) |
| `Private Tech` | **TrueFoundry** | Frontend Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://app.careerpuck.com/job-board/truefoundry/job/5127144008?gh_jid=5127144008) |
| `Private Tech` | **Paytm** | Learning Experience Design Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.lever.co/paytm/c8886602-f1b7-4c08-b181-f4d36b2d0e80) |
| `Private Tech` | **Paytm** | Talent  Acquisition Internship | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.lever.co/paytm/c6b86cd8-7f07-4469-992b-8968ed92739e) |
| `Private Tech` | **FamPay** | People Operations Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.lever.co/fampay/213870db-ddfd-4519-9a57-54691d89cca5) |
| `Private Tech` | **FamPay** | Security Engineer Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.lever.co/fampay/bbbbbfd2-1855-4991-82d5-84ef57607c24) |
| `Private Tech` | **Zeta** | Intern - People Partner | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.lever.co/zeta/331526ff-cb2d-4b93-a812-ff37ebb7edc2) |
| `Private Tech` | **Sarvam AI** | Marketing internship (brand & communication) | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.ashbyhq.com/sarvam/bba82f34-1544-421e-a393-3edd8a5f4cb2) |
| `Private Tech` | **Composio** | Product  Ops Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.ashbyhq.com/composio/cceb9883-7967-45a9-8e37-ed72cec3deff) |
| `Private Tech` | **Certa** | Frontend Engineer - Internship | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.ashbyhq.com/certa/9f7caf0b-46ff-49ab-ae78-62deadec106e) |
| `Private Tech` | **Avery Dennison** | Internship - Customer Service (Bangalore) | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.smartrecruiters.com/AveryDennison/744000158204269) |
| `Private Tech` | **Collinear AI** | Research Scientist Intern - Applied Scientist | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.ashbyhq.com/collinear-ai/ae85fd08-dfd8-42e5-9b3b-9921ba24742b) |
| `Private Tech` | **Pramaana Labs** | Research Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.ashbyhq.com/pramaana-labs/83f179da-9bc8-4146-b217-817b79e78fa0) |
| `Private Tech` | **Paytm** | Intern - Talent Acquisition | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.lever.co/paytm/426a6834-1397-4e65-94af-69874c790805) |
| `Private Tech` | **Paytm** | Talent Acquisition Intern | Live Opening | Paid (Company Standard) | `Rolling` | [Apply Direct](https://jobs.lever.co/paytm/6d7551f7-34c3-46a2-a4e4-18b29f15338c) |
<!-- LIVE_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All internship listings, seasonal windows, and stipend notes are aggregated from public ATS career pages and official university/government portals.
- **Seasonal Estimates & Incomplete Visibility:** Seasonal `Open Now` indicators reflect typical historical application months, **not** guaranteed live seat availability or current-year fee waivers.
- **Verify Independently & No Affiliation:** Always confirm eligibility, application fees, stipends, and exact deadlines directly on each institute or company's official portal before applying. All organization names and trademarks belong to their respective owners.
