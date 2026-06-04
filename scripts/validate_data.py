#!/usr/bin/env python3
"""Validate portfolio sample data for required columns, duplicate keys, and basic quality checks."""
from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

REQUIRED = {
    "change_requests.csv": ["change_id", "created_date", "request_type", "business_area", "status", "owner", "risk_level"],
    "uat_test_cases.csv": ["test_case_id", "change_id", "requirement", "status", "tested_by"],
    "incidents.csv": ["ticket_id", "opened_date", "priority", "category", "sla_met", "resolution_hours"],
    "contracts_agreements.csv": ["agreement_id", "submitted_date", "agreement_type", "status", "risk_level"],
    "audit_log.csv": ["audit_id", "timestamp", "entity_type", "entity_id", "action", "evidence_status"],
    "defects.csv": ["defect_id", "change_id", "test_case_id", "severity", "status"],
    "remediations.csv": ["remediation_id", "source_type", "source_id", "status", "risk_level"],
    "risk_register.csv": ["risk_id", "risk_area", "likelihood", "impact", "risk_score", "status"],
    "business_partners.csv": ["partner_name", "open_requests", "implemented_changes", "avg_satisfaction_score"],
    "training_attendance.csv": ["attendance_id", "session_date", "module", "completed", "quiz_score"],
    "kpi_targets.csv": ["kpi_name", "target", "definition"],
    "release_calendar.csv": ["release_id", "release_window", "release_theme", "planned_changes", "status"],
}

KEYS = {
    "change_requests.csv": "change_id",
    "uat_test_cases.csv": "test_case_id",
    "incidents.csv": "ticket_id",
    "contracts_agreements.csv": "agreement_id",
    "audit_log.csv": "audit_id",
    "defects.csv": "defect_id",
    "remediations.csv": "remediation_id",
    "risk_register.csv": "risk_id",
    "business_partners.csv": "partner_name",
    "training_attendance.csv": "attendance_id",
    "release_calendar.csv": "release_id",
}

def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def fail(message):
    print(f"FAIL: {message}")
    return 1

def main():
    errors = 0
    loaded = {}
    for filename, columns in REQUIRED.items():
        path = DATA / filename
        if not path.exists():
            errors += fail(f"Missing {filename}")
            continue
        rows = read_csv(path)
        loaded[filename] = rows
        if not rows:
            errors += fail(f"{filename} has no data rows")
            continue
        missing = [col for col in columns if col not in rows[0]]
        if missing:
            errors += fail(f"{filename} missing columns: {missing}")
        key = KEYS.get(filename)
        if key:
            values = [row[key] for row in rows]
            duplicates = sorted({v for v in values if values.count(v) > 1})
            if duplicates:
                errors += fail(f"{filename} duplicate key values: {duplicates[:5]}")

    changes = {row["change_id"] for row in loaded.get("change_requests.csv", [])}
    for row in loaded.get("uat_test_cases.csv", []):
        if row["change_id"] not in changes:
            errors += fail(f"UAT case {row['test_case_id']} references missing change {row['change_id']}")

    for row in loaded.get("defects.csv", []):
        if row["change_id"] and row["change_id"] not in changes:
            errors += fail(f"Defect {row['defect_id']} references missing change {row['change_id']}")

    for row in loaded.get("risk_register.csv", []):
        try:
            expected = int(row["likelihood"]) * int(row["impact"])
            if int(row["risk_score"]) != expected:
                errors += fail(f"Risk score mismatch for {row['risk_id']}")
        except ValueError:
            errors += fail(f"Risk score fields must be numeric for {row.get('risk_id')}")

    if errors:
        print(f"Validation completed with {errors} error(s).")
        return 1
    print("All data validation checks passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
