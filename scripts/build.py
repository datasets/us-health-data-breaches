"""Build data/*.csv from the HHS OCR breach portal exports in archive/.
Run: python3 scripts/build.py (no dependencies)."""
import csv
from collections import defaultdict
from datetime import datetime

OUT_FIELDS = ["submission_date", "name", "state", "entity_type", "individuals_affected",
              "breach_type", "breach_location", "business_associate_present", "status", "description"]

rows = []
for path, status in [("archive/archive.csv", "archived"), ("archive/under-investigation.csv", "under investigation")]:
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.reader(f)
        next(r)  # header: two columns are named after JSF objects; order is fixed
        for name, state, etype, n, date, btype, loc, ba, desc, *_ in r:
            rows.append({
                "submission_date": datetime.strptime(date.strip(), "%m/%d/%Y").date().isoformat(),
                "name": " ".join(name.split()),
                "state": state.strip(),
                "entity_type": etype.strip(),
                "individuals_affected": n.strip(),
                "breach_type": btype.strip(),
                "breach_location": loc.strip(),
                "business_associate_present": ba.strip(),
                "status": status,
                "description": "" if desc.strip() == "\\N" else " ".join(desc.split()),
            })

rows.sort(key=lambda x: (x["submission_date"], x["name"]), reverse=True)
with open("data/breaches.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, OUT_FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

by = defaultdict(lambda: {"reports": 0, "reports_hacking": 0, "individuals_affected": 0,
                          "individuals_affected_hacking": 0, "largest": None})
for x in rows:
    y = by[int(x["submission_date"][:4])]
    n = int(x["individuals_affected"] or 0)
    hack = "Hacking/IT Incident" in x["breach_type"]
    y["reports"] += 1
    y["reports_hacking"] += hack
    y["individuals_affected"] += n
    y["individuals_affected_hacking"] += n if hack else 0
    if y["largest"] is None or n > int(y["largest"]["individuals_affected"] or 0):
        y["largest"] = x

with open("data/by-year.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "reports", "reports_hacking", "reports_other", "hacking_share_pct",
                "individuals_affected", "individuals_affected_hacking", "largest_breach", "largest_breach_individuals"])
    for year in sorted(by):
        y = by[year]
        w.writerow([year, y["reports"], y["reports_hacking"], y["reports"] - y["reports_hacking"],
                    round(100 * y["reports_hacking"] / y["reports"], 1), y["individuals_affected"],
                    y["individuals_affected_hacking"], y["largest"]["name"], y["largest"]["individuals_affected"]])
print(len(rows), "reports;", min(x["submission_date"] for x in rows), "to", max(x["submission_date"] for x in rows))
