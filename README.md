# HMP Reservations vs. Final FEC Spend

Compares [House Majority PAC](https://www.thehousemajoritypac.com/) (HMP) early-spring TV/digital reservations with the super PAC's actual final independent-expenditure spending in the 2018, 2020, 2022, and 2024 cycles. Answers: how well did HMP's spring reservations predict where the money actually landed?

## What's here

- `hmp_2018_tv_reservations.csv`, `hmp_2020_tv_reservations.csv`, `hmp_2022_tv_digital_reservations.csv`, `hmp_2024_tv_digital_reservations.csv` — spring reservation announcements, one row per market, transcribed from HMP press releases (links below).
- `hmp_reservations_combined.csv` — all four cycles stacked with a `year` column.
- `data/ie_YYYY.csv` — FEC bulk independent-expenditure files for each cycle (all super PACs, not just HMP). ~50 MB total.
- `aggregate.py` — filters the bulk FEC files to HMP (committee `C00495028`), aggregates by district for each cycle, writes `output/hmp_by_district_*.csv`.
- `crosswalk.py` — the DMA → congressional-district target-group mapping for each cycle, plus incumbent and offensive/defensive classification. This is the hand-curated part.
- `build_workbook.py` — joins reservations + FEC + crosswalk into the final Excel deliverable.
- `output/hmp_reservations_vs_final.xlsx` — the deliverable. Tabs: **Reservations**, **FEC Spend**, **Summary**, **Legend**.

## How to reproduce

```bash
python3 aggregate.py
python3 build_workbook.py
```

No external dependencies beyond `openpyxl` (ships with most Python distributions; install with `pip install openpyxl` if needed).

## Data sources

**Reservations** (HMP press releases):
- 2018: https://www.thehousemajoritypac.com/news/hmp-announces-2018-tv-reservations
- 2020: https://www.thehousemajoritypac.com/news/hmp-announces-51-million-in-2020-tv-reservations
- 2022: https://www.thehousemajoritypac.com/news/house-majority-pac-announces-over-100-million-in-2022-tv-and-digital-reservations
- 2024: https://www.thehousemajoritypac.com/news/house-majority-pac-announces-186-million-in-2024-tv-and-digital-reservations

**Final spend** — FEC bulk downloads of independent expenditures:
- https://www.fec.gov/files/bulk-downloads/YYYY/independent_expenditure_YYYY.csv

Filtered to HMP (FEC committee `C00495028`) and House races only.

## Methodology

Reservations are published at the **media-market (DMA)** level, while FEC spend is reported at the **congressional-district** level. The two don't map 1:1 — a district may be served by multiple DMAs (e.g., NY-19 in both Albany and NYC markets), and a single DMA often serves multiple target districts (e.g., the LA DMA covers several competitive seats simultaneously).

To compare them, markets and districts are clustered into **target groups**. A target group is one or more districts that share one or more reservation markets. When a market covers multiple target districts, all of those districts belong to the same group. Within a group, reservation $ (summed across markets) and final $ (summed across districts) are compared directly.

Districts where HMP had final FEC spend but no early reservation market covered them are labeled `UNRESERVED: XX-NN` and contribute to coverage metrics.

The full per-cycle crosswalk — including incumbent party, incumbent name, and offensive/defensive classification — lives in `crosswalk.py`. Edit it to correct any assignment and re-run `build_workbook.py` to regenerate the xlsx.

## Caveats

- **Reservations are spring-only.** HMP announces a spring-reservation slate each cycle; those announcements are not cumulative. Late-cycle reservations, additions, cancellations, and downsizes are not captured in the reservation side. The reservation total is expected to undershoot the final FEC total.
- **Final FEC spend includes more than TV.** It covers all independent expenditures HMP reported — broadcast, cable, digital, mail, radio. Reservations are primarily broadcast TV (and digital from 2022 on). So final > reservation is the normal case; the comparison is about *allocation shape*, not dollar parity.
- **DMA-to-district assignments involve judgment.** In cases where a DMA serves a district only partially, that district is still included in the target group. See `crosswalk.py` for individual assignments, and `audit: True` flags in that file for low-confidence cases (mostly cancelled or moved reservations).
- **Incumbent/offensive-defensive tags are best-effort.** Classifications are based on pre-cycle party control. Open seats (retirements, redistricting) are noted. Audit rows in the xlsx (highlighted yellow) indicate cases warranting user review.

## Headline finding

| Cycle | Reservation | Final | Coverage | R² (reserved) | R² (all groups) | R² (final-$ weighted) |
|-------|-------------|-------|----------|---------------|-----------------|------------------------|
| 2018  | $43M  | $72M  | 82% | 0.45 | 0.49 | **0.61** |
| 2020  | $52M  | $175M | 48% | 0.09 | 0.006 | **0.006** |
| 2022  | $86M  | $145M | 72% | 0.42 | 0.19 | **0.13** |
| 2024  | $146M | $241M | 94% | 0.66 | 0.66 | **0.87** |

HMP's spring reservations grew dramatically more predictive of final-cycle allocation over time. In 2020 the spring slate skipped major metros (NYC and LA DMAs alone saw ~$36M in final spend with no spring reservation), collapsing the correlation. By 2024, 94% of final dollars landed in markets HMP had already reserved by spring, and the weighted R² of 0.87 indicates reservations tracked final allocation extremely closely — especially in the highest-dollar clusters.

The three R² variants differ in how they treat un-reserved spending and how they weight groups:
- **R² (reserved)** — correlation across reserved groups only; ignores the coverage problem.
- **R² (all groups)** — includes un-reserved DMA clusters (reservation = 0); shows the full picture of what reservations missed.
- **R² (final-$ weighted)** — weighted Pearson correlation where each group contributes in proportion to its final $. Rewards accuracy on high-dollar clusters. Usually the most defensible single number.
