# cms-aco-performance-database

Reproducible builder for the **cms-aco-performance** DuckDB database: every
published vintage of the four public CMS Medicare Shared Savings Program
(MSSP) catalog families, each vintage an exact VARCHAR copy in its own table.

| Family (data.cms.gov) | Tables | Vintages |
|---|---|---|
| Performance Year Financial and Quality Results | `results_2013` … `results_2025`, `results_2019_07` | 14 (PY2013–PY2025 + July–Dec 2019 six-month period) |
| Accountable Care Organizations | `organizations_2014` … `organizations_2026`, `organizations_2019_07` | 14 |
| Accountable Care Organization Participants | `participants_2014` … `participants_2026`, `participants_2019_07` | 14 |
| Number of ACO Assigned Beneficiaries by County | `county_assigned_2016` … `county_assigned_2024`, `county_assigned_2019_07` | 10 |

Plus the `sources` table (one row per pinned official file: URL, SHA-256,
bytes, Last-Modified, retrieval instant, per-vintage data-dictionary link,
performance-period note) and four name-normalizing UNION BY NAME views
(`results`, `organizations`, `participants`, `county_assigned`).

Published release: https://huggingface.co/datasets/Nason/cms-aco-performance-database

## Build

```bash
# sources are frozen in plan.json; downloads verified by SHA-256 before load
uv run python build_database.py --workdir /path/to/work
uv run pytest tests/
```

`tools/freeze_plan.py` regenerates `plan.json` from a fresh verified download
sweep; `tools/check_source.py` is the (manual, annual) upstream drift check.

## Faithful-copy contract

- Every source column stays VARCHAR under its exact source name; blanks load
  as `''` (never NULL); `'-'` and other CMS suppression / not-applicable
  markers are source values and are preserved verbatim.
- Row provenance: `source_vintage`, `source_dataset_id` on every row.
- Vintages are never merged: noncomparable performance periods (PY2013–2015
  first agreement periods starting in 2012; the two six-month 2019 periods)
  stay separate and documented in `sources.period_note`.
- Gates per file: pinned SHA-256/bytes; frozen row count; independent DuckDB
  CSV scan equals the loaded table cell-for-cell (EXCEPT ALL both directions);
  grain uniqueness where declared (`ACO_ID` per results/organizations vintage
  2016+, `ACO_ID × State_ID × County_ID` per county vintage); zero NULLs.

## Semantics worth knowing (from the per-vintage CMS dictionaries)

- `N_AB` is a beneficiary **headcount**; `N_AB_Year_PY` is **person-years**.
- `GenSaveLoss` (generated) ≠ `EarnSaveLoss` (earned after sharing rate,
  quality, sequestration, limits).
- `Sav_rate` is **percent** in PY2024 but a **fraction** in PY2025.
- PY2025 ACO PC Flex: `PC_FLEX_ACO` is `'1'` for 24 ACOs and `'-'` (not `0`)
  otherwise; `EarnSaveLoss` **excludes** the PC Flex settlement adjustment —
  the final paid/owed amount is `EarnSaveLoss_FLEX`; PPCP payments live only
  in the `PPCP_*` aggregates.
- A participant is a TIN-level legal entity, not a clinician; a TIN is not an
  NPI. Pre-2016 rosters and pre-2018 results have no `ACO_ID` (results
  2013–2017 key on `ACO_Num`); 2014–2015 roster names are not unique.
- ACO REACH is a different program and is not in this dataset.
