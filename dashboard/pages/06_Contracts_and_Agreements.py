import streamlit as st
import plotly.express as px
from utils import load_all

st.set_page_config(page_title="Contracts & Agreements", layout="wide")
st.title("Contracts & Agreements Dashboard")
data=load_all(); c=data["contracts"]

completed = c.status.isin(["Approved","Executed"]).sum()
cycle = c.cycle_time_days.dropna().mean()
missing = c.missing_fields.sum()
evidence = (c.audit_evidence_complete=="Yes").mean()*100

k1,k2,k3,k4=st.columns(4)
k1.metric("Agreements", len(c))
k2.metric("Approved/Executed", int(completed))
k3.metric("Avg Cycle Time", f"{cycle:.1f} days")
k4.metric("Evidence Complete", f"{evidence:.1f}%")

l,r=st.columns(2)
with l:
    st.plotly_chart(px.histogram(c, x="status", color="risk_level", title="Agreement Status by Risk"), use_container_width=True)
    st.plotly_chart(px.box(c.dropna(subset=["cycle_time_days"]), x="agreement_type", y="cycle_time_days", title="Cycle Time by Agreement Type"), use_container_width=True)
with r:
    st.plotly_chart(px.bar(c.groupby("business_area", as_index=False).missing_fields.sum(), x="business_area", y="missing_fields", title="Missing Fields by Business Area"), use_container_width=True)
    st.plotly_chart(px.treemap(c, path=["business_area","agreement_type","status"], title="Agreement Portfolio"), use_container_width=True)
st.dataframe(c, use_container_width=True)
