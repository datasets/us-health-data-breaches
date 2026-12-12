#!/usr/bin/env bash
# Download both tabs of the HHS OCR breach portal ("Under Investigation" and
# "Archive") as CSV into archive/. The portal is a JSF app: open the report
# page, switch tab with the same AJAX call the page makes, then press "Export
# as CSV". Element ids (j_idt31 tab view, j_idt386 CSV button) come from the
# page as of 12 Dec 2026 and may change.
set -euo pipefail
cd "$(dirname "$0")/.."
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
J=archive/cookies.txt; rm -f "$J"
FRONT=https://ocrportal.hhs.gov/ocr/breach/breach_frontpage.jsf
REPORT=https://ocrportal.hhs.gov/ocr/breach/breach_report_hip.jsf
c() { curl -sSfL -A "$UA" -b "$J" -c "$J" "$@"; }
vs() { grep -oE 'ViewState:0" value="[^"]*' "$1" | head -1 | sed 's/.*value="//'; }
c -o archive/front.html "$FRONT"
# "View HIPAA Breach Reports" link on the front page
c -o archive/report.html --data-urlencode ocrForm=ocrForm --data-urlencode "ocrForm:j_idt39=ocrForm:j_idt39" \
  --data-urlencode "javax.faces.ViewState=$(vs archive/front.html)" "$FRONT"
V=$(vs archive/report.html)
export_csv() { # $1 tab index, $2 out file
  c -o "$2" -F ocrForm=ocrForm -F "ocrForm:j_idt386=ocrForm:j_idt386" -F "ocrForm:j_idt31_activeIndex=$1" -F "javax.faces.ViewState=$V" "$REPORT"
  head -c 200 "$2" | grep -q '"State","Covered Entity Type"' || { echo "$2: not a breach CSV" >&2; exit 1; }
}
export_csv 0 archive/under-investigation.csv
c -o /dev/null -H 'Faces-Request: partial/ajax' \
  --data-urlencode javax.faces.partial.ajax=true --data-urlencode "javax.faces.source=ocrForm:j_idt31" \
  --data-urlencode "javax.faces.partial.execute=ocrForm:j_idt31" --data-urlencode "javax.faces.partial.render=ocrForm:breachReports ocrForm:results" \
  --data-urlencode javax.faces.behavior.event=tabChange --data-urlencode javax.faces.partial.event=tabChange \
  --data-urlencode "ocrForm:j_idt31_newTab=ocrForm:j_idt31:archiveTab" --data-urlencode "ocrForm:j_idt31_tabindex=1" \
  --data-urlencode ocrForm=ocrForm --data-urlencode "ocrForm:j_idt31_activeIndex=1" --data-urlencode "javax.faces.ViewState=$V" "$REPORT"
export_csv 1 archive/archive.csv
rm -f "$J" archive/*.html
date -u +%Y-%m-%d > archive/retrieved.txt
shasum -a 256 archive/*.csv
