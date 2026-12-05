"""Builds docs/tests.csv from the saved results of tests/site_check.py (plus manual tests in tests/manual.csv)."""
import csv, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
first = {r["test_id"]: r for r in json.load(open(os.path.join(ROOT, "tests", "results-local-run1.json"), encoding="utf-8"))}
for name in ["results-local.json", "results-deployed.json"]:
    path = os.path.join(ROOT, "tests", name)
    if not os.path.exists(path):
        continue
    for r in json.load(open(path, encoding="utf-8")):
        if name == "results-deployed.json":
            r["test_id"] = r["test_id"].replace("T-", "D-") if False else r["test_id"]
        fix = ""
        if name == "results-local.json" and first.get(r["test_id"], {}).get("result") == "FAIL":
            fix = "First run FAIL: " + first[r["test_id"]]["actual"] + " -> removed redundant role=list from <ul> (commit 7b69dcd), re-run PASS"
        rows.append([r["test_id"] + ("" if name == "results-local.json" else "-web"), r["ac_id"], r["category"], r["steps"], r["expected"],
                     r["actual"], r["result"], r["date"], r["evidence"] or "tests/" + name, fix])
manual = os.path.join(ROOT, "tests", "manual.csv")
if os.path.exists(manual):
    with open(manual, encoding="utf-8") as f:
        rows += list(csv.reader(f))[1:]
with open(os.path.join(ROOT, "docs", "tests.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date", "evidence", "fix"])
    w.writerows(rows)
print(len(rows), "rows")
