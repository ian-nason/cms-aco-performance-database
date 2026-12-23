#!/usr/bin/env python3
"""Build the cms-aco-performance DuckDB database.

Scope: the four public CMS Medicare Shared Savings Program (MSSP) catalog
families, every published vintage (frozen in ``plan.json``):

* ``results_*``        - "Performance Year Financial and Quality Results"
                         (14 records: PY2013-PY2025, incl. the separate
                         July-December 2019 six-month performance period file)
* ``organizations_*``  - "Accountable Care Organizations" (14 records, 2014-2026)
* ``participants_*``   - "Accountable Care Organization Participants"
                         (14 records, 2014-2026)
* ``county_assigned_*``- "Number of Accountable Care Organization Assigned
                         Beneficiaries by County" (10 records, 2016-2024)

Faithful-copy rules (same contract as the other CMS datapond builds):

* every source column stays VARCHAR under its exact source name (case,
  spacing and punctuation preserved); blanks load as '' (never NULL) so CMS
  suppression markers stay distinct from zeros and NULLs;
* row provenance ``source_vintage`` (the catalog vintage label) and
  ``source_dataset_id`` (the data.cms.gov dataset UUID) are appended;
* each vintage stays its own physical table - noncomparable performance
  periods are never merged; family views normalize column NAMES only
  (documented mapping) and never values.

Per-file gates: scratch bytes match the frozen sha256/bytes; loaded row count
== frozen plan in BOTH readers; the loaded table's row multiset equals an
independent python-csv scan of the same file cell-for-cell (order-free
SHA-256 multiset digest); grain uniqueness where the plan declares one; zero
NULLs in source columns.

Usage:
  python build_database.py --workdir WORK [--downloads DIR] [--skip-gzip]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import duckdb
from datapond_build import (Checker, build_columns_table, connect,
                            ensure_metadata, export_dictionary)
from datapond_build.publish import detect_build_provenance

REPO = Path(__file__).resolve().parent
PLAN_PATH = REPO / "plan.json"
DB_NAME = "cms-aco-performance.duckdb"
DEFAULT_DOWNLOADS = Path("/home/inason/datapond-scratch/run-20261222-fable/cms-aco/downloads")

PROVENANCE_COLS = ("source_vintage", "source_dataset_id")

# grain declarations by normalized name (verified empirically against every
# vintage before freezing; organizations 2014/2015 have no ACO_ID and duplicate
# legal names, participants ACO x LBN repeats, so those carry no grain gate).
# Header spellings vary by vintage ('ACO ID' / 'aco_id' / 'ACO_ID'); the gate
# resolves the actual verbatim column via normalize().
GRAIN_KEYS = {
    "results": (["aco_id"], ["aco_num"]),
    "organizations": (["aco_id"],),
    "county_beneficiaries": (["aco_id", "state_id", "county_id"],),
}


def resolve_grain(role: str, header: list[str]) -> list[str] | None:
    for cand in GRAIN_KEYS.get(role, ()):  # first candidate fully present wins
        by_norm = {normalize(c): c for c in header}
        if all(k in by_norm for k in cand):
            return [by_norm[k] for k in cand]
    return None

JOIN_HINTS = {
    "ACO_ID": "MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages (absent before 2016 rosters / 2018 results)",
    "aco_id": "MSSP ACO identifier; joins results/organizations/participants/county tables of aligned vintages",
    "source_vintage": "catalog vintage label; joins sources.vintage",
    "source_dataset_id": "data.cms.gov dataset UUID; joins sources.dataset_uuid",
}

TABLE_DESCRIPTIONS_STATIC = {
    "sources": "One row per pinned official CMS source file: catalog identity, download URL, SHA-256, bytes, HTTP Last-Modified, retrieval instant, catalog temporal coverage, row/column counts, vintage-specific data dictionary reference and performance-period note.",
}

FAMILY_DESC = {
    "results": ("MSSP Performance Year Financial and Quality Results PUF, {vintage} vintage, exact VARCHAR copy. "
                "One row per ACO. Benchmark/expenditure/savings dollar fields and quality measures as published; "
                "suppression markers and blanks preserved."),
    "organizations": ("MSSP Accountable Care Organizations roster, {vintage} vintage, exact VARCHAR copy. "
                      "One row per ACO (pre-2016 vintages carry no ACO_ID and names are not unique)."),
    "participants": ("MSSP ACO Participants roster, {vintage} vintage, exact VARCHAR copy. One row per listed "
                     "participant legal business name (TIN-level legal entity, NOT an individual clinician or NPI) "
                     "per ACO; repeats exist in the source."),
    "county_beneficiaries": ("Number of MSSP ACO assigned beneficiaries by county, {vintage} vintage, exact VARCHAR "
                             "copy. One row per ACO x state x county; person-year and headcount fields as published "
                             "(small cells suppressed by CMS)."),
}


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def quote(ident: str) -> str:
    return '"' + ident.replace('"', '""') + '"'


def normalize(col: str) -> str:
    """Normalized alias used ONLY in family views (documented name mapping)."""
    c = col.strip().lower()
    c = c.replace("+", "_plus")
    c = re.sub(r"[^a-z0-9]+", "_", c)
    return c.strip("_")


# county 2016-2018 long headers -> the 2019+ short names (same fields per the
# official data dictionary; name mapping only, values untouched)
COUNTY_LONG_TO_SHORT = {
    "aco_id": "aco_id", "state_name": "state_name", "county_name": "county_name",
    "state_id": "state_id", "county_id": "county_id", "year": "year",
    "esrd_assigned_beneficiary_person_years": "ab_psn_yrs_esrd",
    "disabled_assigned_beneficiary_person_years": "ab_psn_yrs_dis",
    "aged_dual_assigned_beneficiary_person_years": "ab_psn_yrs_agdu",
    "aged_non_dual_assigned_beneficiary_person_years": "ab_psn_yrs_agnd",
    "total_assigned_beneficiary_person_years": "tot_ab_psn_yrs",
    "total_assigned_beneficiaries": "tot_ab",
}


def load_plan() -> dict:
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    files = plan["files"]
    assert len(files) == 52
    assert len({f["table"] for f in files}) == 52
    assert len({f["dataset_uuid"] for f in files}) == 52
    return plan


def _multiset_digest(rows) -> str:
    """Order-independent digest of a row multiset (cells joined by 0x1f)."""
    ser = sorted("\x1f".join(r) for r in rows)
    h = hashlib.sha256()
    for line in ser:
        h.update(line.encode("utf-8"))
        h.update(b"\x1e")
    return h.hexdigest()


def ingest_file(con, item: dict, downloads: Path, log) -> dict:
    table = item["table"]
    path = downloads / item["dataset_uuid"] / item["file"]
    # gate 0: source identity
    size = path.stat().st_size
    digest = sha256_file(path)
    if size != item["bytes"] or digest != item["sha256"]:
        raise SystemExit(f"{table}: source identity mismatch bytes={size} sha256={digest}")

    header = item["header"]
    ncol = len(header)

    # independent reader #1: python csv — header gate + row multiset digest
    py_rows = 0
    with open(path, newline="", encoding=item["encoding"]) as fh:
        rd = csv.reader(fh)
        file_header = next(rd)
        if file_header != header:
            raise SystemExit(f"{table}: header drift vs frozen plan")
        py_cells = []
        for row in rd:
            if len(row) != ncol:
                raise SystemExit(f"{table}: ragged row at {py_rows + 1}")
            py_cells.append(row)
            py_rows += 1
    py_digest = _multiset_digest(py_cells)
    del py_cells

    # primary load: DuckDB CSV reader, positional (header names never parsed by
    # DuckDB — the quoted verbatim plan names are applied in the SELECT)
    scan_path = path
    tmp = None
    if item["encoding"] != "utf-8":  # latin-1 / BOM'd files: plain-utf-8 temp copy
        tmp = path.parent / (item["file"] + ".utf8.tmp")
        tmp.write_text(path.read_text(encoding=item["encoding"]), encoding="utf-8")
        scan_path = tmp
    names = [f"c{i}" for i in range(ncol)]
    scan = (f"read_csv({str(scan_path)!r}, header=false, skip=1, all_varchar=true, "
            f"delim=',', quote='\"', escape='\"', "
            f"names=[{', '.join(repr(c) for c in names)}], "
            f"force_not_null=[{', '.join(repr(c) for c in names)}])")
    sel = ", ".join(f"{n} AS {quote(c)}" for n, c in zip(names, header))
    con.execute(f"DROP TABLE IF EXISTS {quote(table)}")
    con.execute(
        f"CREATE TABLE {quote(table)} AS SELECT {sel}, "
        f"{item['vintage']!r} AS source_vintage, {item['dataset_uuid']!r} AS source_dataset_id "
        f"FROM {scan}")
    if tmp:
        tmp.unlink()

    # gate 1: row count vs frozen plan (both readers)
    got = con.execute(f"SELECT count(*) FROM {quote(table)}").fetchone()[0]
    if got != item["rows"] or py_rows != item["rows"]:
        raise SystemExit(f"{table}: rows duckdb={got} python={py_rows} != plan {item['rows']}")

    # gate 2: cross-reader cell equality — the loaded table's row multiset must
    # equal the independent python-csv scan's multiset exactly
    collist = ", ".join(quote(c) for c in header)
    db_rows = con.execute(f"SELECT {collist} FROM {quote(table)}").fetchall()
    if any(any(c is None for c in r) for r in db_rows):
        raise SystemExit(f"{table}: NULL cell from DuckDB CSV load")
    db_digest = _multiset_digest(db_rows)
    del db_rows
    if db_digest != py_digest:
        raise SystemExit(f"{table}: cross-reader multiset mismatch {db_digest} != {py_digest}")

    # gate 3: zero NULLs in source columns
    nullable = con.execute(
        "SELECT count(*) FROM (SELECT * FROM " + quote(table) + ") t WHERE " +
        " OR ".join(f"{quote(c)} IS NULL" for c in header)).fetchone()[0]
    if nullable:
        raise SystemExit(f"{table}: {nullable} NULL source cells")

    # gate 4: grain uniqueness where declared
    grain_cols = resolve_grain(item["role"], header)
    if grain_cols:
        k = ", ".join(quote(c) for c in grain_cols)
        dup = con.execute(f"SELECT count(*) FROM (SELECT {k} FROM {quote(table)} "
                          f"GROUP BY {k} HAVING count(*) > 1)").fetchone()[0]
        if dup:
            raise SystemExit(f"{table}: grain {grain_cols} not unique ({dup} dup keys)")

    # normalization collision check (view safety)
    norms = [normalize(c) for c in header]
    if len(set(norms)) != len(norms):
        raise SystemExit(f"{table}: normalized column collision")

    log(f"  {table}: {got:,} rows OK (grain={grain_cols})")
    return {"table": table, "rows": got, "sha256": digest, "bytes": size,
            "grain": grain_cols, "checked_utc": utcnow()}


def gzip_source(item: dict, downloads: Path, out_dir: Path) -> dict:
    """Deterministic gzip of the pinned source CSV into sources/<table>.csv.gz."""
    src = downloads / item["dataset_uuid"] / item["file"]
    dst = out_dir / f"{item['table']}.csv.gz"
    with open(src, "rb") as fi, open(dst, "wb") as fo:
        gz = gzip.GzipFile(fileobj=fo, mode="wb", compresslevel=9, mtime=0)
        shutil.copyfileobj(fi, gz)
        gz.close()
    # roundtrip
    h = hashlib.sha256()
    with gzip.open(dst, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    if h.hexdigest() != item["sha256"]:
        raise SystemExit(f"{item['table']}: gzip roundtrip mismatch")
    return {"member": item["file"], "gz": dst.name, "gz_bytes": dst.stat().st_size,
            "gz_sha256": sha256_file(dst), "member_sha256": item["sha256"]}


def build_sources_table(con, plan: dict) -> None:
    con.execute("DROP TABLE IF EXISTS sources")
    con.execute("""
        CREATE TABLE sources (
          table_name VARCHAR, role VARCHAR, family_title VARCHAR, title VARCHAR,
          vintage VARCHAR, dataset_uuid VARCHAR, url VARCHAR, source_file VARCHAR,
          bytes BIGINT, sha256 VARCHAR, last_modified VARCHAR, retrieved_utc VARCHAR,
          catalog_modified VARCHAR, catalog_temporal_start VARCHAR, catalog_temporal_end VARCHAR,
          encoding VARCHAR, rows BIGINT, cols INTEGER,
          dictionary_title VARCHAR, dictionary_page VARCHAR, dictionary_file_url VARCHAR,
          period_note VARCHAR)""")
    for f in plan["files"]:
        dict_url = f["dictionary_files"][0]["url"] if f.get("dictionary_files") else f.get("dictionary_page")
        con.execute("INSERT INTO sources VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", [
            f["table"], f["role"], f["family_title"], f["title"], f["vintage"],
            f["dataset_uuid"], f["url"], f["file"], f["bytes"], f["sha256"],
            f["last_modified"], f["retrieved_utc"], f["catalog_modified"],
            f["catalog_temporal_start"], f["catalog_temporal_end"], f["encoding"],
            f["rows"], f["cols"], f.get("dictionary_title"), f.get("dictionary_page"),
            dict_url, f["period_note"]])


def family_view_sql(plan: dict, role: str, view: str) -> str:
    branches = []
    for f in sorted((x for x in plan["files"] if x["role"] == role), key=lambda x: x["vintage"]):
        sel = []
        for c in f["header"]:
            alias = normalize(c)
            if role == "county_beneficiaries":
                alias = COUNTY_LONG_TO_SHORT.get(alias, alias)
            sel.append(f"{quote(f['table'])}.{quote(c)} AS {quote(alias)}")
        sel.append("source_vintage")
        sel.append("source_dataset_id")
        sel.append(f"'{f['table']}' AS source_table")
        branches.append("SELECT " + ", ".join(sel) + f" FROM {quote(f['table'])}")
    inner = "\nUNION ALL BY NAME\n".join(branches)
    if role == "results":
        return (f"CREATE VIEW {view} AS SELECT COALESCE(u.aco_id, u.aco_num) AS aco_id_unified, u.* "
                f"FROM (\n{inner}\n) u")
    return f"CREATE VIEW {view} AS SELECT * FROM (\n{inner}\n)"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--downloads", default=str(DEFAULT_DOWNLOADS))
    ap.add_argument("--skip-gzip", action="store_true")
    args = ap.parse_args()

    workdir = Path(args.workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    downloads = Path(args.downloads)
    logf = open(workdir / "build.log", "a")

    def log(msg: str) -> None:
        line = f"{utcnow()} {msg}"
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    plan = load_plan()
    db_path = workdir / DB_NAME
    con = connect(db_path, fresh=True, memory_limit="3GB", threads=2,
                  temp_dir=workdir / "duckdb_tmp")

    log(f"build start: {len(plan['files'])} files -> {db_path}")
    receipts = []
    gzips = []
    for item in plan["files"]:
        receipts.append(ingest_file(con, item, downloads, log))
        if not args.skip_gzip:
            gzips.append(gzip_source(item, downloads, REPO / "sources"))

    build_sources_table(con, plan)
    n_src = con.execute("SELECT count(*) FROM sources").fetchone()[0]
    assert n_src == 52

    # family views
    for role, view in (("results", "results"), ("organizations", "organizations"),
                       ("participants", "participants"), ("county_beneficiaries", "county_assigned")):
        con.execute(f"DROP VIEW IF EXISTS {view}")
        con.execute(family_view_sql(plan, role, view))
        v = con.execute(f"SELECT count(*) FROM {view}").fetchone()[0]
        expect = sum(f["rows"] for f in plan["files"] if f["role"] == role)
        if v != expect:
            raise SystemExit(f"view {view}: {v} != {expect}")
        log(f"  view {view}: {v:,} rows")

    # metadata / dictionary
    descriptions = dict(TABLE_DESCRIPTIONS_STATIC)
    for f in plan["files"]:
        d = FAMILY_DESC[f["role"]].format(vintage=f["vintage"])
        if f["period_note"]:
            d += " " + f["period_note"]
        descriptions[f["table"]] = d
    ensure_metadata(con, descriptions=descriptions,
                    source_url=plan["landing_results"],
                    license="United States government work (public domain)",
                    replace=True)
    build_columns_table(con, join_hints=JOIN_HINTS, quiet=True)
    export_dictionary(con, REPO / "DICTIONARY.md",
                      title="cms-aco-performance data dictionary",
                      intro=[
                          "Source: [CMS Medicare Shared Savings Program public use files](" + plan["landing_results"] + ")",
                          "Methodology: " + plan["methodology"],
                          "All source columns are exact VARCHAR copies (blanks '' preserve CMS suppression markers; "
                          "'-' markers are source values). Family views (`results`, `organizations`, `participants`, "
                          "`county_assigned`) normalize column NAMES only and add `source_table`; values are never changed.",
                      ])

    # final checks
    ck = Checker("cms-aco-performance build gates")
    total = sum(f["rows"] for f in plan["files"])
    ck.query(con, "52 source files in sources", "SELECT count(*) FROM sources", lambda n: n == 52)
    ck.query(con, f"total source rows {total}",
             "SELECT (SELECT count(*) FROM results) + (SELECT count(*) FROM organizations) + "
             "(SELECT count(*) FROM participants) + (SELECT count(*) FROM county_assigned)",
             lambda n: n == total)
    ck.query(con, "PY2025 PC Flex ACOs = 24",
             "SELECT count(*) FROM results_2025 WHERE PC_FLEX_ACO = '1'", lambda n: n == 24)
    ck.query(con, "PY2025 non-PC-Flex marker is '-' (448)",
             "SELECT count(*) FROM results_2025 WHERE PC_FLEX_ACO = '-'", lambda n: n == 448)
    ck.query(con, "control invariant: PY2024+PY2025 = 948 rows",
             "SELECT (SELECT count(*) FROM results_2024) + (SELECT count(*) FROM results_2025)",
             lambda n: n == 948)
    ck.query(con, "control invariant: 529 distinct ACO_IDs across PY2024/PY2025",
             "SELECT count(DISTINCT ACO_ID) FROM (SELECT ACO_ID FROM results_2024 "
             "UNION ALL SELECT ACO_ID FROM results_2025)", lambda n: n == 529)
    ck.query(con, "control invariant: 419 ACOs in both PY2024 and PY2025",
             "SELECT count(*) FROM (SELECT ACO_ID FROM results_2024 INTERSECT SELECT ACO_ID FROM results_2025)",
             lambda n: n == 419)
    ck.query(con, "2019 July file: all rows six-month flag",
             "SELECT count(*) FROM results_2019_07 WHERE Participation_Six_Months <> '1'", lambda n: n == 0)
    ck.query(con, "results view aco_id_unified never NULL",
             "SELECT count(*) FROM results WHERE aco_id_unified IS NULL", lambda n: n == 0)
    ck.report()
    ck.exit_if_failed()

    con.close()

    receipt = {
        "plan_frozen_utc": plan["frozen_utc"],
        "db": DB_NAME,
        "db_bytes": db_path.stat().st_size,
        "db_sha256": sha256_file(db_path),
        "tables": receipts,
        "gzip_sources": gzips,
        "build": detect_build_provenance("python build_database.py"),
        "duckdb": duckdb.__version__,
    }
    (REPO / "evidence" / "build-receipt.json").write_text(json.dumps(receipt, indent=1) + "\n")
    log(f"DONE db={db_path} bytes={receipt['db_bytes']} sha256={receipt['db_sha256']}")


if __name__ == "__main__":
    main()
