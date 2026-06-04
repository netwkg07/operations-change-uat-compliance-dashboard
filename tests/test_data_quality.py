from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read_csv(name):
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_change_requests_have_multiple_statuses():
    rows = read_csv("change_requests.csv")
    assert len(rows) >= 50
    assert len({row["status"] for row in rows}) >= 5


def test_uat_references_valid_changes():
    changes = {row["change_id"] for row in read_csv("change_requests.csv")}
    for row in read_csv("uat_test_cases.csv"):
        assert row["change_id"] in changes


def test_incident_sla_values_are_valid():
    for row in read_csv("incidents.csv"):
        assert row["sla_met"] in {"Yes", "No"}
        assert int(row["resolution_hours"]) > 0


def test_risk_score_calculation():
    for row in read_csv("risk_register.csv"):
        assert int(row["risk_score"]) == int(row["likelihood"]) * int(row["impact"])
