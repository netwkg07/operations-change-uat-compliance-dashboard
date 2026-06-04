import streamlit as st
import plotly.express as px
from utils import load_all

st.set_page_config(page_title="Compliance & Audit", layout="wide")
st.title("Compliance & Audit Dashboard")
data=load_all(); audit=data["audit"]; rem=data["remediations"]; risks=data["risks"]

evidence = audit.evidence_status.isin(["Complete","Not Required"]).mean()*100
missing = (audit.evidence_status=="Missing").sum()
rem_complete = (rem.status=="Complete").mean()*100
high_risks = ((risks.risk_score>=15) & (risks.status != "Closed")).sum()

c1,c2,c3,c4=st.columns(4)
c1.metric("Audit Evidence Health", f"{evidence:.1f}%")
c2.metric("Missing Evidence", int(missing))
c3.metric("Remediation Complete", f"{rem_complete:.1f}%")
c4.metric("Open High Risks", int(high_risks))

l,r=st.columns(2)
with l:
    st.plotly_chart(px.histogram(audit, x="evidence_status", color="entity_type", title="Audit Evidence by Entity Type"), use_container_width=True)
    st.plotly_chart(px.bar(audit.groupby("performed_by", as_index=False).size(), x="performed_by", y="size", title="Audit Activity by Performer"), use_container_width=True)
with r:
    st.plotly_chart(px.histogram(rem, x="status", color="risk_level", title="Remediation Status by Risk"), use_container_width=True)
    st.plotly_chart(px.scatter(risks, x="likelihood", y="impact", size="risk_score", color="status", hover_name="risk_id", title="Control Risk Matrix"), use_container_width=True)
st.dataframe(rem, use_container_width=True)
