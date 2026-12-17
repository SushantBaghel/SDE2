"""Read and update the SDE2 DSA plan sheet (plans/SDE2-DSA-plan.xlsx).

Run with the repo's venv:  .venv/bin/python scripts/dsa_sheet.py <command>

Commands:
  next [--topic TEXT] [--count N]   next problems that are not Done, in plan order
  find TEXT                         look a problem up by (part of) its name
  mark TEXT [--status S] [--revise Yes|No] [--note TEXT]
                                    update a problem's row (default status: Done)
  stats                             solved / total / behind, and per-topic progress

Problems come from the Plan tab, then the Additions tab.
"""
import argparse
import datetime as dt
import os
import sys

import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHEET = os.path.join(ROOT, "plans", "SDE2-DSA-plan.xlsx")
LOCK = os.path.join(ROOT, "plans", "~$SDE2-DSA-plan.xlsx")
STATUSES = ("To do", "In progress", "Done")
COLS = ("Date", "Problem", "Level", "Status", "Topic", "Asked at", "List", "Revise", "Notes")
PLAN_TABS = ("Plan", "Additions")  # problems are scheduled in these tabs, in this order


def load():
    wb = openpyxl.load_workbook(SHEET)
    rows = []
    for tab in PLAN_TABS:
        if tab not in wb.sheetnames:
            continue
        ws = wb[tab]
        hdr_row = next(r for r in range(1, 20) if ws.cell(r, 2).value == "Problem")
        header = [c.value for c in ws[hdr_row]]
        idx = {name: header.index(name) for name in COLS}
        for row in ws.iter_rows(min_row=hdr_row + 1):
            if row[idx["Problem"]].value:
                rows.append({name: row[i] for name, i in idx.items()})
    done = []
    for row in wb["Already done"].iter_rows(min_row=2, values_only=True):
        if row[0]:
            done.append(row)
    return wb, rows, done


def fmt(r):
    v = {k: c.value for k, c in r.items()}
    date = v["Date"].date().isoformat() if isinstance(v["Date"], dt.datetime) else v["Date"]
    lines = [
        f"Problem : {v['Problem']}   ({r['Problem'].parent.title} tab, row {r['Problem'].row})",
        f"Level   : {v['Level']}   Topic: {v['Topic']}",
        f"Planned : {date}   Status: {v['Status']}   Revise: {v['Revise'] or '-'}",
        f"Asked at: {v['Asked at']}",
        f"List    : {v['List']}",
    ]
    if v["Notes"]:
        lines.append(f"Notes   : {v['Notes']}")
    return "\n".join(lines)


def match(rows, text):
    t = text.lower().strip()
    exact = [r for r in rows if r["Problem"].value.lower() == t]
    return exact or [r for r in rows if t in r["Problem"].value.lower()]


def cmd_next(args):
    _, rows, _ = load()
    todo = [r for r in rows if r["Status"].value != "Done"]
    if args.topic:
        todo = [r for r in todo if args.topic.lower() in (r["Topic"].value or "").lower()]
    # Unfinished "In progress" problems come before untouched ones.
    todo.sort(key=lambda r: (r["Status"].value != "In progress", r["Date"].value,
                             PLAN_TABS.index(r["Problem"].parent.title), r["Problem"].row))
    if not todo:
        print("Nothing left that matches." if args.topic else "Every problem in the plan is Done.")
        return
    print("\n\n".join(fmt(r) for r in todo[: args.count]))


def cmd_find(args):
    _, rows, done = load()
    hits = match(rows, args.text)
    for r in hits:
        print(fmt(r) + "\n")
    t = args.text.lower()
    for d in done:
        if t in d[0].lower():
            print(f"Already done sheet: {d[0]} ({d[1]}, {d[2]}), solved on {d[4]:%Y-%m-%d}")
            hits.append(d)
    if not hits:
        print(f"'{args.text}' is not in the sheet.")


def cmd_mark(args):
    if os.path.exists(LOCK):
        sys.exit("The sheet is open in Excel. Close it first, or your next save in Excel will overwrite this change.")
    if args.status not in STATUSES:
        sys.exit(f"Status must be one of {STATUSES}")
    wb, rows, _ = load()
    hits = match(rows, args.text)
    if len(hits) != 1:
        names = ", ".join(r["Problem"].value for r in hits) or "none"
        sys.exit(f"Need exactly one match for '{args.text}', found: {names}")
    r = hits[0]
    r["Status"].value = args.status
    if args.revise:
        r["Revise"].value = args.revise.capitalize()
    if args.note:
        old = r["Notes"].value
        r["Notes"].value = f"{old}; {args.note}" if old else args.note
    wb.save(SHEET)
    print("Updated:\n" + fmt(r))


def cmd_stats(_args):
    _, rows, done = load()
    today = dt.datetime.combine(dt.date.today(), dt.time())
    solved = sum(r["Status"].value == "Done" for r in rows)
    behind = [r for r in rows if r["Date"].value < today and r["Status"].value != "Done"]
    revise = [r for r in rows if r["Revise"].value == "Yes"]
    print(f"Plan: {solved}/{len(rows)} done, {len(behind)} behind schedule, "
          f"{len(revise)} marked for revision. Already-done sheet: {len(done)}.")
    topics = {}
    for r in rows:
        t = topics.setdefault(r["Topic"].value, [0, 0])
        t[1] += 1
        t[0] += r["Status"].value == "Done"
    for name, (d, n) in topics.items():
        print(f"  {name:32} {d}/{n}")
    if behind:
        print("Behind: " + ", ".join(r["Problem"].value for r in behind))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("next")
    n.add_argument("--topic")
    n.add_argument("--count", type=int, default=1)
    f = sub.add_parser("find")
    f.add_argument("text")
    m = sub.add_parser("mark")
    m.add_argument("text")
    m.add_argument("--status", default="Done")
    m.add_argument("--revise", choices=["Yes", "No", "yes", "no"])
    m.add_argument("--note")
    sub.add_parser("stats")
    args = p.parse_args()
    {"next": cmd_next, "find": cmd_find, "mark": cmd_mark, "stats": cmd_stats}[args.cmd](args)


if __name__ == "__main__":
    main()
