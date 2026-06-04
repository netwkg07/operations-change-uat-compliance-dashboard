import streamlit as st
from utils import load_all

st.set_page_config(page_title="Operations Change, UAT & Compliance Dashboard", layout="wide")

st.title("Operations Change, UAT & Compliance Dashboard")
st.caption("Portfolio-grade lab for operations projects, system changes, UAT, production support, compliance, contracts, reporting, metrics, and auditing.")

data = load_all()
changes = data["changes"]
uat = data["uat"]
incidents = data["incidents"]
contracts = data["contracts"]
audit = data["audit"]

implemented = (changes["status"] == "Implemented").sum()
completion_rate = round(implemented / len(changes) * 100, 1)
uat_pass = uat["status"].isin(["Pass", "Retest Pass"]).sum()
uat_complete = uat["status"].isin(["Pass", "Fail", "Retest Pass"]).sum()
uat_pass_rate = round(uat_pass / uat_complete * 100, 1) if uat_complete else 0
sla_rate = round((incidents["sla_met"] == "Yes").mean() * 100, 1)
evidence_rate = round(audit["evidence_status"].isin(["Complete", "Not Required"]).mean() * 100, 1)
contract_cycle = round(contracts["cycle_time_days"].dropna().mean(), 1)

k1,k2,k3,k4,k5 = st.columns(5)
k1.metric("Change Completion", f"{completion_rate}%", f"{implemented} implemented")
k2.metric("UAT Pass Rate", f"{uat_pass_rate}%", f"{uat_complete} completed cases")
k3.metric("SLA Compliance", f"{sla_rate}%", "production support")
k4.metric("Audit Evidence", f"{evidence_rate}%", "complete/not required")
k5.metric("Agreement Cycle Time", f"{contract_cycle} days", "approved/executed")

st.markdown("### Dashboard Pages")
st.write("Use the Streamlit sidebar to open the dedicated dashboards:")
st.markdown("""
- **Executive Overview** — KPI summary, trends, and risk snapshot  
- **Change Operations** — change lifecycle, ownership, risk, and efficiency impact  
- **UAT & Defects** — acceptance testing readiness, pass/fail status, defect severity  
- **Production Support** — incidents, SLA compliance, root causes, support categories  
- **Compliance & Audit** — audit evidence, remediation tracking, and control health  
- **Contracts & Agreements** — agreement status, review cycle time, risk, evidence  
- **Business Partner Analytics** — requests by partner, satisfaction, support channels  
- **Data Explorer** — searchable data tables for demo walkthroughs
""")

st.markdown("### Interview Demo Positioning")
st.info("This project simulates how an operations team tracks system changes, process improvements, UAT, compliance evidence, production issues, contract/agreement reviews, reporting, metrics, and audit readiness.")
