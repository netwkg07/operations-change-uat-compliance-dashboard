import streamlit as st
import plotly.express as px
from utils import load_all

st.set_page_config(page_title="Executive Overview", layout="wide")
st.title("Executive Operations Overview")
data = load_all()
changes, uat, inc, audit, risks = data["changes"], data["uat"], data["incidents"], data["audit"], data["risks"]

implemented = (changes.status == "Implemented").sum()
completion_rate = implemented / len(changes) * 100
uat_pass_rate = uat.status.isin(["Pass", "Retest Pass"]).sum() / uat.status.isin(["Pass", "Fail", "Retest Pass"]).sum() * 100
sla = (inc.sla_met == "Yes").mean() * 100
evidence = audit.evidence_status.isin(["Complete", "Not Required"]).mean() * 100
open_high_risks = ((risks.status != "Closed") & (risks.risk_score >= 15)).sum()

c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Change Completion", f"{completion_rate:.1f}%")
c2.metric("UAT Pass Rate", f"{uat_pass_rate:.1f}%")
c3.metric("SLA Compliance", f"{sla:.1f}%")
c4.metric("Audit Evidence", f"{evidence:.1f}%")
c5.metric("Open High Risks", int(open_high_risks))

left,right = st.columns(2)
with left:
    st.plotly_chart(px.histogram(changes, x="status", color="risk_level", title="Change Status by Risk Level"), use_container_width=True)
    st.plotly_chart(px.bar(changes.groupby("business_area", as_index=False)["estimated_hours_saved_monthly"].sum(), x="business_area", y="estimated_hours_saved_monthly", title="Estimated Monthly Hours Saved by Business Area"), use_container_width=True)
with right:
    trend = changes.assign(month=changes.created_date.dt.to_period("M").astype(str)).groupby("month", as_index=False).size()
    st.plotly_chart(px.line(trend, x="month", y="size", markers=True, title="Change Request Intake Trend"), use_container_width=True)
    st.plotly_chart(px.scatter(risks, x="likelihood", y="impact", size="risk_score", color="status", hover_name="risk_id", title="Risk Register Heat View"), use_container_width=True)
