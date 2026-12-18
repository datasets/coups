"""Build coups d'etat worldwide from Powell and Thyne's list.

archive/pt_20260829.csv  https://jonathanmpowell.com/wp-content/uploads/2026/08/pt_20260829.csv
    (version V2026.08.29; coup 2 = successful, 1 = failed)
-> data/coups.csv   one row per coup attempt, with a region from the Correlates of War code
-> data/annual.csv  successful and failed attempts per year, 1950 to the latest year

Run: python3 scripts/build.py
"""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "pt_20260829.csv"


def region(ccode):
    # Correlates of War state code blocks.
    c = int(ccode)
    if c < 200:
        return "Americas"
    if c < 400:
        return "Europe"
    if c < 630:
        return "Africa"
    if c < 700:
        return "Middle East"
    return "Asia and Oceania"


def main():
    with open(ROOT / "archive" / SOURCE, newline="", encoding="utf-8-sig") as f:
        raw = list(csv.DictReader(f))
    assert raw and set(raw[0]) >= {"country", "ccode", "year", "month", "day", "coup", "version"}, raw[0].keys()
    rows = []
    for r in raw:
        assert r["coup"] in ("1", "2"), r
        y, m, d = int(r["year"]), int(r["month"]), int(r["day"])
        rows.append([f"{y:04d}-{m:02d}-{d:02d}", y, r["country"], int(r["ccode"]), region(r["ccode"]),
                     "successful" if r["coup"] == "2" else "failed"])
    rows.sort(key=lambda x: (x[0], x[2]))
    keys = [(x[0], x[2]) for x in rows]
    assert len(set(keys)) == len(keys), "duplicate date and country"
    with open(ROOT / "data" / "coups.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "year", "country", "cow_code", "region", "outcome"])
        w.writerows(rows)
    ok = Counter(x[1] for x in rows if x[5] == "successful")
    bad = Counter(x[1] for x in rows if x[5] == "failed")
    with open(ROOT / "data" / "annual.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "successful", "failed", "attempts"])
        for y in range(1950, max(x[1] for x in rows) + 1):
            w.writerow([y, ok[y], bad[y], ok[y] + bad[y]])
    print(f"{len(rows)} coup attempts ({sum(ok.values())} successful), {rows[0][0]} to {rows[-1][0]}; version {raw[0]['version']}")


if __name__ == "__main__":
    main()
