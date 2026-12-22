import csv
import hashlib
import json
import sys
from pathlib import Path

import duckdb
import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

import build_database as bd  # noqa: E402

PLAN = json.loads((REPO / "plan.json").read_text())


def test_plan_integrity():
    files = PLAN["files"]
    assert len(files) == 52
    assert len({f["table"] for f in files}) == 52
    assert len({f["dataset_uuid"] for f in files}) == 52
    assert PLAN["total_rows"] == sum(f["rows"] for f in files) == 1428979
    by_role = {}
    for f in files:
        by_role.setdefault(f["role"], []).append(f)
    assert len(by_role["results"]) == 14
    assert len(by_role["organizations"]) == 14
    assert len(by_role["participants"]) == 14
    assert len(by_role["county_beneficiaries"]) == 10


def test_plan_control_anchors():
    """PY2024-revised / PY2025 pins must equal the independently published
    948-record control package (Nason/cms-aco-py2024-revised-py2025)."""
    f24 = next(f for f in PLAN["files"] if f["table"] == "results_2024")
    f25 = next(f for f in PLAN["files"] if f["table"] == "results_2025")
    assert f24["sha256"] == "b32873e80634f122bc6ce8ef9614c0a87f44852e27ebb6b0217284c4a8a19c62"
    assert f24["bytes"] == 437855 and f24["rows"] == 476 and f24["cols"] == 189
    assert f25["sha256"] == "dd313fbece2ebc7859545d67f51da95fc45a76a2b06c88b18aebb09c057a492d"
    assert f25["bytes"] == 446651 and f25["rows"] == 472 and f25["cols"] == 200
    assert f25["dataset_uuid"] == "73b2ce14-351d-40ac-90ba-ec9e1f5ba80c"


def test_normalize():
    assert bd.normalize("ACO_ID ") == "aco_id"
    assert bd.normalize("track_1+") == "track_1_plus"
    assert bd.normalize("SNF_3-Day_Rule_Waiver") == "snf_3_day_rule_waiver"
    assert bd.normalize("ACO Legal or Name/Doing Business As") == "aco_legal_or_name_doing_business_as"


def test_county_mapping_covers_long_headers():
    f16 = next(f for f in PLAN["files"] if f["table"] == "county_assigned_2016")
    f24 = next(f for f in PLAN["files"] if f["table"] == "county_assigned_2024")
    short = {bd.COUNTY_LONG_TO_SHORT[bd.normalize(c)] for c in f16["header"]}
    assert short == {bd.normalize(c) for c in f24["header"]}


def _plan_item(tmp_path, rows, header=("ACO_ID", "Val")):
    path = tmp_path / "t.csv"
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    data = path.read_bytes()
    item = {
        "table": "results_9999", "role": "results", "vintage": "9999-01-01",
        "dataset_uuid": "fixture-uuid", "file": "t.csv",
        "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
        "rows": len(rows), "cols": len(header), "header": list(header),
        "encoding": "utf-8",
    }
    d = tmp_path / "fixture-uuid"
    d.mkdir()
    (d / "t.csv").write_bytes(data)
    return item, tmp_path


def test_fixture_ingest_preserves_blanks(tmp_path):
    item, downloads = _plan_item(tmp_path, [["A1", ""], ["A2", "-"], ["A3", "0"]])
    con = duckdb.connect()
    rec = bd.ingest_file(con, item, downloads, lambda m: None)
    assert rec["rows"] == 3
    got = dict(con.execute('SELECT "ACO_ID", "Val" FROM "results_9999"').fetchall())
    assert got == {"A1": "", "A2": "-", "A3": "0"}
    nulls = con.execute('SELECT count(*) FROM "results_9999" WHERE "Val" IS NULL').fetchone()[0]
    assert nulls == 0


def test_fixture_duplicate_grain_rejected(tmp_path):
    item, downloads = _plan_item(tmp_path, [["A1", "x"], ["A1", "y"]])
    con = duckdb.connect()
    with pytest.raises(SystemExit):
        bd.ingest_file(con, item, downloads, lambda m: None)


def test_fixture_header_drift_rejected(tmp_path):
    item, downloads = _plan_item(tmp_path, [["A1", "x"]])
    item["header"] = ["ACO_ID", "Other"]
    con = duckdb.connect()
    with pytest.raises(SystemExit):
        bd.ingest_file(con, item, downloads, lambda m: None)


def test_fixture_identity_mismatch_rejected(tmp_path):
    item, downloads = _plan_item(tmp_path, [["A1", "x"]])
    item["sha256"] = "0" * 64
    con = duckdb.connect()
    with pytest.raises(SystemExit):
        bd.ingest_file(con, item, downloads, lambda m: None)
