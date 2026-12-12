Hacking now causes more than four in five breaches of Americans' health records, up from one in 25 in 2010. This dataset lists every breach affecting 500 or more people that hospitals, insurers and their contractors have reported to the US Department of Health and Human Services and that it has published, from October 2009 to 13 November 2026: 8,188 reports, with a yearly summary.

## What stands out

- **The rise in breaches is all hacking.** Reports went from about 200 a year in 2010-2012 to roughly 700-800 a year since 2021. Hacking reports rose from 8 in 2010 to more than 600 a year since 2023, while breaches from other causes (stolen laptops, lost files, staff looking where they shouldn't) fell from about 190 in 2010 to about 130 in 2024.
- **2024 was the worst year by people affected.** Reports in 2024 covered about 290 million individuals, two thirds of them in one attack: the ransomware attack on Change Healthcare, which processes insurance claims and payments, affecting 193 million. A person caught in several breaches is counted each time, so this is not a count of different people.
- **The biggest breaches are recent.** Of the ten largest, eight were reported since 2019; the exceptions are Anthem (79 million, 2015) and Premera Blue Cross (11 million, 2015).

## Data

- `data/by-year.csv`: one row per year: reports, reports caused by hacking and by other causes, hacking's share, individuals affected (all and by hacking) and the year's largest breach.
- `data/breaches.csv`: one row per breach report, newest first: date reported, organisation, state, type of organisation, individuals affected, type of breach, where the data was held (server, email, paper, laptop), whether a contractor was involved, whether the case is still under investigation, and the Office for Civil Rights' summary where it has written one.

## Method

The portal publishes two lists: cases still under investigation (the portal says these are reports from the last 24 months, though a few are older) and an archive of the rest. Both were downloaded with the portal's own CSV export and joined; no report appears in both. The portal has no report numbers, and three identical rows for McEwen & Associates (21 August 2025, 500 people) are kept as published. A report counts as hacking when its type of breach includes "Hacking/IT Incident" (86 reports list more than one type, 15 of them including hacking). Years are the year the breach was reported, which can be months after it happened. Counts of individuals are what the organisation reported, often an early estimate; yearly totals add up the known counts (one report has none). "Other causes" means every report not labelled as hacking, including 11 with an unknown or blank type. HHS publishes reports after checking them, so the latest weeks may be incomplete.

## Source and licence

US Department of Health and Human Services, Office for Civil Rights, [Breach Portal: Notice to the Secretary of HHS Breach of Unsecured Protected Health Information](https://ocrportal.hhs.gov/ocr/breach/breach_report.jsf), "Under Investigation" and "Archive" tabs, CSV export, retrieved 12 December 2026 (latest report 13 November 2026). The portal says: "As required by section 13402(e)(4) of the HITECH Act, the Secretary must post a list of breaches of unsecured protected health information affecting 500 or more individuals."

The portal states no licence or terms. We treat the list as public domain (`US-PD`): it is compiled and published by a US federal agency, which makes it a work of the US government (17 U.S.C. 105), and it records facts reported to it. Credit: US Department of Health and Human Services, Office for Civil Rights.

## Upkeep

Frozen snapshot of 12 December 2026. `scripts/fetch.sh` downloads both lists again (the raw exports are in `archive/`, SHA-256 `6d2216a7…` for the archive and `594bfd76…` for the open cases) and `scripts/build.py` rebuilds the CSVs.
