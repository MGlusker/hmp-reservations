#!/usr/bin/env python3
"""Build the HMP reservations-vs-final xlsx.

Tabs:
  1. Reservations    — long format: year, market, state, reservation $, source_link
  2. FEC Spend       — long format: year, state, district, DMA crosswalk, incumbent,
                       off/def, support $, oppose $, total $, filing_link
  3. Summary         — per target-group × cycle reservation vs final + deltas + R²
  4. Legend          — methodology notes
"""
import csv
import math
from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from crosswalk import GROUPS, UNRES_GROUPS, all_groups, market_to_group_index, district_to_group_index

BASE = Path(__file__).parent
DATA = BASE / "data"
OUT_DIR = BASE / "output"
OUT_XLSX = OUT_DIR / "hmp_reservations_vs_final.xlsx"
HMP_ID = "C00495028"
CYCLES = [2018, 2020, 2022, 2024]

RESERVATION_SOURCE_LINKS = {
    2018: "https://www.thehousemajoritypac.com/news/hmp-announces-2018-tv-reservations",
    2020: "https://www.thehousemajoritypac.com/news/hmp-announces-51-million-in-2020-tv-reservations",
    2022: "https://www.thehousemajoritypac.com/news/house-majority-pac-announces-over-100-million-in-2022-tv-and-digital-reservations",
    2024: "https://www.thehousemajoritypac.com/news/house-majority-pac-announces-186-million-in-2024-tv-and-digital-reservations",
}

BOLD = Font(bold=True)
HEADER_FILL = PatternFill("solid", fgColor="DDDDDD")
AUDIT_FILL = PatternFill("solid", fgColor="FFF2CC")


def read_reservations():
    rows = []
    path = BASE / "hmp_reservations_combined.csv"
    with path.open(newline="") as f:
        for r in csv.DictReader(f):
            yr = int(r["year"])
            rows.append({
                "year": yr,
                "market": r["market"].strip(),
                "state": r["state"].strip(),
                "amount_usd": float(r["amount_usd"]),
                "source_link": RESERVATION_SOURCE_LINKS.get(yr, ""),
            })
    return rows


def fec_filing_link(state, district, year):
    """Link to HMP's IEs for this district-cycle, filtered on FEC.gov."""
    return (
        "https://www.fec.gov/data/independent-expenditures/"
        f"?data_type=processed&committee_id={HMP_ID}"
        f"&candidate_office_state={state}"
        f"&candidate_office_district={int(district):02d}"
        f"&two_year_transaction_period={year}"
    )


def aggregate_fec_by_district(year):
    """Return list of {state, district, support, oppose, total, candidates}"""
    path = DATA / f"ie_{year}.csv"
    acc = defaultdict(lambda: {"S": 0.0, "O": 0.0, "cands": {}})
    with path.open(newline="", encoding="utf-8", errors="replace") as f:
        for row in csv.DictReader(f):
            if row.get("spe_id") != HMP_ID:
                continue
            if (row.get("can_office") or "").upper() != "H":
                continue
            state = (row.get("can_office_state") or "").upper().strip()
            try:
                dist = f"{int(row.get('can_office_dis') or ''):02d}"
            except ValueError:
                dist = (row.get("can_office_dis") or "??").strip()
            so = (row.get("sup_opp") or "").upper().strip()
            amt = float(row.get("exp_amo") or 0)
            cand = (row.get("cand_name") or "").strip()
            party = (row.get("cand_pty_aff") or "").strip()
            key = (state, dist)
            if so == "O":
                acc[key]["O"] += amt
            else:
                acc[key]["S"] += amt
            if cand:
                acc[key]["cands"].setdefault(cand, party)
    out = []
    for (st, d), v in acc.items():
        cand_list = "; ".join(f"{c} ({p})" for c, p in v["cands"].items())
        out.append({
            "year": year, "state": st, "district": d,
            "support": v["S"], "oppose": v["O"],
            "total": v["S"] + v["O"],
            "candidates": cand_list,
        })
    return out


def summarize_district_grouping(year, fec_rows):
    """Map each FEC row to its group (if any). Also compute UN-RESERVED groups."""
    idx = district_to_group_index(year)
    # mark each fec row with its group
    for r in fec_rows:
        groups = idx.get((r["state"], r["district"]), [])
        if groups:
            # pick the group whose markets list is shortest (most specific)
            g = min(groups, key=lambda x: len(x["markets"]))
            r["group_name"] = g["name"]
            # collect markets
            r["dma_crosswalk"] = ", ".join(g["markets"])
            # look up incumbent/type for this exact district in the group
            dmatch = next(
                (d for d in g["districts"] if d["state"] == r["state"] and d["district"] == r["district"]),
                None,
            )
            if dmatch:
                r["incumbent"] = f"{dmatch.get('incumbent_party', '?')} — {dmatch.get('incumbent_name', '?')}"
                r["race_type"] = dmatch.get("race_type", "?")
                r["audit"] = dmatch.get("audit", False)
                r["notes"] = dmatch.get("notes", "")
            else:
                r["incumbent"] = ""
                r["race_type"] = ""
                r["audit"] = False
                r["notes"] = ""
        else:
            r["group_name"] = f"UNRESERVED: {r['state']}-{r['district']}"
            r["dma_crosswalk"] = ""
            r["incumbent"] = ""
            r["race_type"] = ""
            r["audit"] = False
            r["notes"] = "Un-reserved — no early reservation market covered this district."
    return fec_rows


def build_group_totals(year, fec_rows_with_group, reservation_rows):
    """Per group for given cycle: sum reservation $ (from markets) and final $ (from FEC)."""
    # group -> reservation total, final total, reservation markets list, districts list
    group_data = {}
    # reservation side: use market_to_group_index
    m2g = market_to_group_index(year)
    # sum reservations per group
    for r in reservation_rows:
        if r["year"] != year:
            continue
        g = m2g.get(r["market"].lower().strip())
        if g is None:
            continue
        gd = group_data.setdefault(g["name"], {"reservation": 0.0, "final": 0.0,
                                                "markets": set(), "districts": set(),
                                                "incumbents": set(), "race_types": set(),
                                                "districts_final": {}})
        gd["reservation"] += r["amount_usd"]
        gd["markets"].add(r["market"])
    # also seed groups that had a reservation (even if 0-matched — shouldn't happen)
    # includes un-reserved DMA groups too (those will have reservation = 0)
    for g in all_groups(year):
        gd = group_data.setdefault(g["name"], {"reservation": 0.0, "final": 0.0,
                                               "markets": set(), "districts": set(),
                                               "incumbents": set(), "race_types": set(),
                                               "districts_final": {}})
        gd["markets"].update(g["markets"])
        for d in g["districts"]:
            gd["districts"].add(f"{d['state']}-{d['district']}")
            gd["incumbents"].add(f"{d['state']}-{d['district']}: {d.get('incumbent_party', '?')} {d.get('incumbent_name', '?')}")
            gd["race_types"].add(d.get("race_type", "?"))
    # final side: sum fec rows into their group (but don't re-add incumbent strings —
    # those come from GROUPS source of truth above)
    for r in fec_rows_with_group:
        name = r["group_name"]
        gd = group_data.setdefault(name, {"reservation": 0.0, "final": 0.0,
                                           "markets": set(), "districts": set(),
                                           "incumbents": set(), "race_types": set(),
                                           "districts_final": {}})
        gd["final"] += r["total"]
        gd["districts"].add(f"{r['state']}-{r['district']}")
        gd["districts_final"][f"{r['state']}-{r['district']}"] = r["total"]
        # only populate incumbent/type for UNRESERVED groups (not covered by GROUPS seeding)
        if name.startswith("UNRESERVED:"):
            if r["incumbent"]:
                gd["incumbents"].add(f"{r['state']}-{r['district']}: {r['incumbent']}")
            if r["race_type"]:
                gd["race_types"].add(r["race_type"])
    return group_data


def compute_pearson_r(xs, ys):
    n = len(xs)
    if n < 2:
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    denx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    deny = math.sqrt(sum((y - my) ** 2 for y in ys))
    if denx == 0 or deny == 0:
        return None
    return num / (denx * deny)


def compute_weighted_pearson_r(xs, ys, ws):
    """Weighted Pearson correlation. w_i is each point's weight (e.g., final $)."""
    if len(xs) < 2 or sum(ws) == 0:
        return None
    W = sum(ws)
    mx = sum(w * x for w, x in zip(ws, xs)) / W
    my = sum(w * y for w, y in zip(ws, ys)) / W
    num = sum(w * (x - mx) * (y - my) for w, x, y in zip(ws, xs, ys))
    denx = math.sqrt(sum(w * (x - mx) ** 2 for w, x in zip(ws, xs)))
    deny = math.sqrt(sum(w * (y - my) ** 2 for w, y in zip(ws, ys)))
    if denx == 0 or deny == 0:
        return None
    return num / (denx * deny)


def write_workbook():
    wb = Workbook()
    wb.remove(wb.active)  # drop default sheet

    reservations = read_reservations()

    # tab 1: reservations
    ws = wb.create_sheet("Reservations")
    headers = ["Year", "Market", "State", "Reservation $", "Source Link"]
    ws.append(headers)
    for r in reservations:
        ws.append([r["year"], r["market"], r["state"], r["amount_usd"], r["source_link"]])
    style_header(ws, len(headers))
    set_col_widths(ws, [8, 28, 8, 16, 50])
    # format amounts as currency
    for row in ws.iter_rows(min_row=2, min_col=4, max_col=4):
        for c in row:
            c.number_format = '"$"#,##0'

    # tab 2: FEC spend per district-cycle
    ws = wb.create_sheet("FEC Spend")
    headers = ["Year", "State", "District", "Candidates (party)", "Support $",
               "Oppose $", "Total $", "DMA Crosswalk", "Incumbent", "Race Type",
               "Audit?", "Notes", "FEC Filing Link"]
    ws.append(headers)
    all_fec_rows_by_cycle = {}
    for yr in CYCLES:
        fec = aggregate_fec_by_district(yr)
        fec = summarize_district_grouping(yr, fec)
        fec.sort(key=lambda r: (-r["total"], r["state"], r["district"]))
        all_fec_rows_by_cycle[yr] = fec
        for r in fec:
            ws.append([
                r["year"], r["state"], r["district"], r["candidates"],
                r["support"], r["oppose"], r["total"],
                r["dma_crosswalk"], r["incumbent"], r["race_type"],
                "YES" if r["audit"] else "", r["notes"],
                fec_filing_link(r["state"], r["district"], r["year"]),
            ])
    style_header(ws, len(headers))
    set_col_widths(ws, [6, 6, 8, 35, 13, 13, 13, 30, 32, 11, 7, 40, 70])
    for row in ws.iter_rows(min_row=2, min_col=5, max_col=7):
        for c in row:
            c.number_format = '"$"#,##0'
    # highlight audit rows
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        audit_cell = row[10]
        if audit_cell.value == "YES":
            for c in row:
                c.fill = AUDIT_FILL

    # tab 3: Summary
    ws = wb.create_sheet("Summary")
    headers = ["Year", "Target Group", "Markets", "Districts", "Incumbents",
               "Race Type(s)", "Reservation $", "Final $", "Delta $ (Final-Res)",
               "% of Cycle Reservation", "% of Cycle Final"]
    ws.append(headers)
    # build per-cycle and combined stats
    per_cycle_stats = {}
    summary_rows = []
    for yr in CYCLES:
        gd = build_group_totals(yr, all_fec_rows_by_cycle[yr], reservations)
        cycle_res_total = sum(v["reservation"] for v in gd.values())
        cycle_fin_total = sum(v["final"] for v in gd.values())
        # sort by final desc
        sorted_groups = sorted(gd.items(), key=lambda kv: -kv[1]["final"])
        xs, ys = [], []  # for r²: only include groups with reservation > 0 (i.e. reserved groups)
        xs_all, ys_all, ws_all = [], [], []  # including un-reserved (reservation=0)
        for name, v in sorted_groups:
            res = v["reservation"]
            fin = v["final"]
            row = [
                yr, name,
                "; ".join(sorted(v["markets"])) if v["markets"] else "",
                "; ".join(sorted(v["districts"])),
                "; ".join(sorted(v["incumbents"])),
                "; ".join(sorted(v["race_types"])),
                res, fin, fin - res,
                res / cycle_res_total if cycle_res_total else 0,
                fin / cycle_fin_total if cycle_fin_total else 0,
            ]
            summary_rows.append(row)
            if res > 0:
                xs.append(res / cycle_res_total if cycle_res_total else 0)
                ys.append(fin / cycle_fin_total if cycle_fin_total else 0)
            xs_all.append(res / cycle_res_total if cycle_res_total else 0)
            ys_all.append(fin / cycle_fin_total if cycle_fin_total else 0)
            ws_all.append(fin)  # weight by final $
        r_reserved = compute_pearson_r(xs, ys)
        r_all = compute_pearson_r(xs_all, ys_all)
        r_weighted = compute_weighted_pearson_r(xs_all, ys_all, ws_all)
        # coverage metric: final spend in groups that had any reservation / total final
        reserved_final = sum(v["final"] for v in gd.values() if v["reservation"] > 0)
        coverage = reserved_final / cycle_fin_total if cycle_fin_total else 0
        per_cycle_stats[yr] = {
            "reservation_total": cycle_res_total,
            "final_total": cycle_fin_total,
            "r_reserved": r_reserved,
            "r2_reserved": r_reserved ** 2 if r_reserved is not None else None,
            "r_all": r_all,
            "r2_all": r_all ** 2 if r_all is not None else None,
            "r_weighted": r_weighted,
            "r2_weighted": r_weighted ** 2 if r_weighted is not None else None,
            "coverage": coverage,
            "num_groups": len(gd),
        }
    for row in summary_rows:
        ws.append(row)
    style_header(ws, len(headers))
    set_col_widths(ws, [6, 40, 35, 24, 40, 22, 15, 15, 15, 12, 12])
    for row in ws.iter_rows(min_row=2, min_col=7, max_col=9):
        for c in row:
            c.number_format = '"$"#,##0'
    for row in ws.iter_rows(min_row=2, min_col=10, max_col=11):
        for c in row:
            c.number_format = '0.0%'

    # Summary metrics block — append below data
    start_row = ws.max_row + 3
    ws.cell(row=start_row, column=1, value="PREDICTIVITY METRICS").font = BOLD
    ws.cell(row=start_row + 1, column=1, value="Cycle").font = BOLD
    for col, label in enumerate(
        ["Reservation Total", "Final Total", "Coverage",
         "R (reserved only)", "R² (reserved only)",
         "R (all groups)", "R² (all groups)",
         "R (final-$ weighted)", "R² (final-$ weighted)",
         "# groups"],
        start=2,
    ):
        ws.cell(row=start_row + 1, column=col, value=label).font = BOLD
    r = start_row + 2
    for yr, s in per_cycle_stats.items():
        ws.cell(row=r, column=1, value=yr)
        ws.cell(row=r, column=2, value=s["reservation_total"]).number_format = '"$"#,##0'
        ws.cell(row=r, column=3, value=s["final_total"]).number_format = '"$"#,##0'
        ws.cell(row=r, column=4, value=s["coverage"]).number_format = "0.0%"
        ws.cell(row=r, column=5, value=s["r_reserved"] if s["r_reserved"] is not None else "")
        ws.cell(row=r, column=6, value=s["r2_reserved"] if s["r2_reserved"] is not None else "")
        ws.cell(row=r, column=7, value=s["r_all"] if s["r_all"] is not None else "")
        ws.cell(row=r, column=8, value=s["r2_all"] if s["r2_all"] is not None else "")
        ws.cell(row=r, column=9, value=s["r_weighted"] if s["r_weighted"] is not None else "")
        ws.cell(row=r, column=10, value=s["r2_weighted"] if s["r2_weighted"] is not None else "")
        ws.cell(row=r, column=11, value=s["num_groups"])
        r += 1

    # tab 4: Legend
    ws = wb.create_sheet("Legend")
    legend = [
        ("HMP Reservations vs Final FEC — Methodology", ""),
        ("", ""),
        ("Reservations tab", "Early-cycle (spring) TV/digital reservations announced by HMP for each market. Not cumulative — late-cycle additions are not included here by design."),
        ("FEC Spend tab", "Final independent expenditures reported by HMP (FEC committee C00495028) for each House district in each cycle. Pulled from FEC bulk independent_expenditure_YYYY.csv. Support = support of a D candidate; Oppose = opposition to R candidate. Total = S + O. DMA Crosswalk = market(s) that cover this district in HMP's early reservations (blank if none)."),
        ("Summary tab", "Per target-group × cycle comparison. A target group = one or more districts sharing early reservation markets. Un-reserved districts (no early market) appear as groups named 'UNRESERVED: XX-NN'."),
        ("Audit flag", "Rows flagged in yellow indicate best-effort classifications needing user confirmation (e.g. cancelled reservations, uncertain incumbent)."),
        ("Predictivity metrics", "Three R² variants between each group's share of that cycle's reservation $ and share of that cycle's final $: (1) reserved-only — only groups with reservation > 0; (2) all groups — includes un-reserved DMA clusters (reservation = 0); (3) final-$ weighted — weighted Pearson where each group's contribution scales with its final $. The weighted version is usually the most defensible single number because it reflects dollar magnitudes. Coverage = share of final $ that landed in groups with any reservation."),
        ("Source links", "Reservation source_link column is blank — fill with URL of the press release or news story that announced each reservation (e.g. Politico Playbook, Punchbowl, HMP press release)."),
        ("FEC filing link", "Each FEC row links to FEC.gov's filtered independent-expenditure view for that committee, district, and cycle."),
        ("Race type", "Offensive = HMP attacking an R-held seat (includes open R seats). Defensive = HMP defending a D-held seat. Open = new seat (post-redistricting) with no prior incumbent."),
    ]
    for k, v in legend:
        ws.append([k, v])
    style_header(ws, 2)
    set_col_widths(ws, [32, 110])
    for row in ws.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")

    OUT_DIR.mkdir(exist_ok=True)
    wb.save(OUT_XLSX)
    print(f"wrote {OUT_XLSX}")
    print("\nPer-cycle predictivity:")
    for yr, s in per_cycle_stats.items():
        def fmt(v): return f"{v:.3f}" if v is not None else " n/a "
        print(f"  {yr}: res=${s['reservation_total']:>12,.0f} "
              f"fin=${s['final_total']:>12,.0f} "
              f"cov={s['coverage']:.1%} "
              f"R²(res)={fmt(s['r2_reserved'])} "
              f"R²(all)={fmt(s['r2_all'])} "
              f"R²(wtd)={fmt(s['r2_weighted'])} "
              f"n={s['num_groups']}")


def style_header(ws, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=1, column=c)
        cell.font = BOLD
        cell.fill = HEADER_FILL
    ws.freeze_panes = "A2"


def set_col_widths(ws, widths):
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


if __name__ == "__main__":
    write_workbook()
