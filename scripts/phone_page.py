"""Build a phone-friendly, searchable page of every problem in the DSA plan sheet.

Run:  .venv/bin/python scripts/phone_page.py
Writes build/phone/index.html (git-ignored). Publish that file as the
"DSA plan" artifact to see the sheet on your phone. The page is read-only:
the sheet in plans/ stays the source of truth.
"""
import datetime as dt
import json
import os

import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHEET = os.path.join(ROOT, "plans", "SDE2-DSA-plan.xlsx")
OUT = os.path.join(ROOT, "build", "phone", "index.html")
COLS = ("Date", "Problem", "Level", "Status", "Topic", "Asked at", "List", "Revise", "Notes")


def iso(v):
    return v.date().isoformat() if isinstance(v, dt.datetime) else (v or "")


def rows():
    wb = openpyxl.load_workbook(SHEET, data_only=True)
    out = []
    for tab in ("Plan", "Additions"):
        ws = wb[tab]
        hdr = next(r for r in range(1, 20) if ws.cell(r, 2).value == "Problem")
        header = [c.value for c in ws[hdr]]
        ix = {n: header.index(n) for n in COLS}
        for r in ws.iter_rows(min_row=hdr + 1, values_only=True):
            if r[ix["Problem"]]:
                out.append({
                    "d": iso(r[ix["Date"]]), "p": r[ix["Problem"]], "l": r[ix["Level"]] or "",
                    "s": r[ix["Status"]] or "To do", "t": r[ix["Topic"]] or "",
                    "a": r[ix["Asked at"]] or "", "li": r[ix["List"]] or "",
                    "r": r[ix["Revise"]] or "", "n": r[ix["Notes"]] or "", "tab": tab,
                })
    for r in wb["Already done"].iter_rows(min_row=2, values_only=True):
        if r[0]:
            out.append({"d": iso(r[4]), "p": r[0], "l": r[1] or "", "s": "Done", "t": r[2] or "",
                        "a": r[3] or "", "li": "", "r": "", "n": "", "tab": "Already done"})
    rules = [r[0] for r in wb["How to use"].iter_rows(values_only=True) if r[0]]
    return out, rules


def main():
    data, rules = rows()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "phone_page.html")) as f:
        tpl = f.read()
    payload = json.dumps({"rows": data, "rules": rules, "built": dt.date.today().isoformat()},
                         ensure_ascii=False).replace("</", "<\\/")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write(tpl.replace("__DATA__", payload))
    print(f"Wrote {OUT} ({len(data)} problems)")


if __name__ == "__main__":
    main()
