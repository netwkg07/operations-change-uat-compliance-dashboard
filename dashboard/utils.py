from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

@pd.api.extensions.register_dataframe_accessor("ops")
class OpsAccessor:
    def __init__(self, pandas_obj):
        self._obj = pandas_obj

    def pct(self, numerator, denominator):
        return 0 if denominator == 0 else round(numerator / denominator * 100, 1)


def load_csv(name, date_cols=None):
    df = pd.read_csv(DATA / name)
    for col in date_cols or []:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df


def load_all():
    return {
        "changes": load_csv("change_requests.csv", ["created_date", "target_date", "implemented_date"]),
        "uat": load_csv("uat_test_cases.csv", ["tested_date"]),
        "incidents": load_csv("incidents.csv", ["opened_date", "resolved_date"]),
        "contracts": load_csv("contracts_agreements.csv", ["submitted_date", "target_completion_date", "completed_date"]),
        "audit": load_csv("audit_log.csv", ["timestamp"]),
        "defects": load_csv("defects.csv", ["opened_date"]),
        "remediations": load_csv("remediations.csv", ["opened_date", "target_date", "effectiveness_check_due"]),
        "risks": load_csv("risk_register.csv"),
        "partners": load_csv("business_partners.csv", ["last_review_date"]),
        "training": load_csv("training_attendance.csv", ["session_date"]),
        "releases": load_csv("release_calendar.csv", ["release_window"]),
        "targets": load_csv("kpi_targets.csv"),
    }


def kpi_card(label, value, help_text=None):
    return {"label": label, "value": value, "help": help_text or ""}
