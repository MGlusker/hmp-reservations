#!/usr/bin/env python3
"""Aggregate HMP (C00495028) independent expenditures by district and cycle."""
import csv
from collections import defaultdict
from pathlib import Path

HMP_ID = "C00495028"
CYCLES = [2018, 2020, 2022, 2024]
DATA_DIR = Path(__file__).parent / "data"
OUT_DIR = Path(__file__).parent / "output"
OUT_DIR.mkdir(exist_ok=True)


def parse_amount(s):
    s = (s or "").strip()
    if not s:
        return 0.0
    try:
        return float(s)
    except ValueError:
        return 0.0


def aggregate_cycle(year):
    path = DATA_DIR / f"ie_{year}.csv"
    # key: (state, district) -> {"support": $, "oppose": $, "candidates": {cand: {S:$, O:$, party:...}}}
    districts = defaultdict(lambda: {"support": 0.0, "oppose": 0.0,
                                     "cands": defaultdict(lambda: {"S": 0.0, "O": 0.0, "party": ""})})
    total_rows = 0
    hmp_rows = 0
    with path.open(newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total_rows += 1
            if row.get("spe_id") != HMP_ID:
                continue
            hmp_rows += 1
            office = (row.get("can_office") or "").upper()
            if office != "H":  # House-only (HMP only does House)
                continue
            state = (row.get("can_office_state") or "").upper().strip()
            dist_raw = (row.get("can_office_dis") or "").strip()
            # normalize district: "01" style, "00"/"AL" for at-large
            try:
                dist = f"{int(dist_raw):02d}"
            except ValueError:
                dist = dist_raw or "??"
            so = (row.get("sup_opp") or "").upper().strip()
            amt = parse_amount(row.get("exp_amo"))
            cand = (row.get("cand_name") or "").strip()
            party = (row.get("cand_pty_aff") or "").strip()
            key = (state, dist)
            if so == "S":
                districts[key]["support"] += amt
                districts[key]["cands"][cand]["S"] += amt
            elif so == "O":
                districts[key]["oppose"] += amt
                districts[key]["cands"][cand]["O"] += amt
            else:
                # some rows may lack S/O; still count to a bucket
                districts[key]["support"] += amt
                districts[key]["cands"][cand]["S"] += amt
            if party and not districts[key]["cands"][cand]["party"]:
                districts[key]["cands"][cand]["party"] = party
    return districts, total_rows, hmp_rows


def main():
    # per-cycle district CSV
    all_district_totals = defaultdict(lambda: defaultdict(lambda: {"S": 0.0, "O": 0.0}))
    summary_rows = []

    for yr in CYCLES:
        districts, total, hmp = aggregate_cycle(yr)
        print(f"[{yr}] total IE rows: {total:,} | HMP rows: {hmp:,} | districts: {len(districts)}")
        # write cycle detail
        out_path = OUT_DIR / f"hmp_by_district_{yr}.csv"
        with out_path.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["state", "district", "support_$", "oppose_$", "total_$",
                        "candidates_supported", "candidates_opposed"])
            for (state, dist), d in sorted(districts.items(),
                                            key=lambda x: -(x[1]["support"] + x[1]["oppose"])):
                supported = "; ".join(
                    f"{c} ({v['party']})" for c, v in d["cands"].items() if v["S"] > 0
                )
                opposed = "; ".join(
                    f"{c} ({v['party']})" for c, v in d["cands"].items() if v["O"] > 0
                )
                total_d = d["support"] + d["oppose"]
                w.writerow([state, dist, f"{d['support']:.2f}", f"{d['oppose']:.2f}",
                            f"{total_d:.2f}", supported, opposed])
                all_district_totals[(state, dist)][yr] = {"S": d["support"], "O": d["oppose"]}

    # combined long-form summary (one row per district-cycle)
    combined_path = OUT_DIR / "hmp_by_district_all_cycles.csv"
    with combined_path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["state", "district", "cycle", "support_$", "oppose_$", "total_$"])
        for (state, dist), cycles in sorted(all_district_totals.items()):
            for yr in CYCLES:
                d = cycles.get(yr)
                if not d:
                    continue
                w.writerow([state, dist, yr, f"{d['S']:.2f}", f"{d['O']:.2f}",
                            f"{d['S'] + d['O']:.2f}"])

    # wide-form pivot (district × cycle totals)
    wide_path = OUT_DIR / "hmp_by_district_wide.csv"
    with wide_path.open("w", newline="") as f:
        w = csv.writer(f)
        header = ["state", "district"]
        for yr in CYCLES:
            header += [f"{yr}_support", f"{yr}_oppose", f"{yr}_total"]
        header += ["grand_total"]
        w.writerow(header)
        for (state, dist), cycles in sorted(all_district_totals.items()):
            row = [state, dist]
            gt = 0.0
            for yr in CYCLES:
                d = cycles.get(yr, {"S": 0.0, "O": 0.0})
                row += [f"{d['S']:.2f}", f"{d['O']:.2f}", f"{d['S'] + d['O']:.2f}"]
                gt += d["S"] + d["O"]
            row.append(f"{gt:.2f}")
            w.writerow(row)

    print(f"\nWrote files to {OUT_DIR}/")


if __name__ == "__main__":
    main()
