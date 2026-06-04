import streamlit as st
import plotly.express as px
from utils import load_all

st.set_page_config(page_title="Change Operations", layout="wide")
st.title("Change Operations Dashboard")
data=load_all(); changes=data["changes"]; releases=data["releases"]

status_filter = st.multiselect("Status", sorted(changes.status.unique()), default=sorted(changes.status.unique()))
area_filter = st.multiselect("Business Area", sorted(changes.business_area.unique()), default=sorted(changes.business_area.unique()))
view = changes[changes.status.isin(status_filter) & changes.business_area.isin(area_filter)]

c1,c2,c3,c4=st.columns(4)
c1.metric("Total Changes", len(view))
c2.metric("High/Critical Risk", int(view.risk_level.isin(["High","Critical"]).sum()))
c3.metric("Approvals Required", int((view.approval_required=="Yes").sum()))
c4.metric("Monthly Hours Saved", int(view.estimated_hours_saved_monthly.sum()))

l,r=st.columns(2)
with l:
    st.plotly_chart(px.sunburst(view, path=["business_area","request_type","status"], values="estimated_hours_saved_monthly", title="Change Portfolio Breakdown"), use_container_width=True)
    st.plotly_chart(px.bar(view.groupby(["owner","status"], as_index=False).size(), x="owner", y="size", color="status", title="Change Workload by Owner"), use_container_width=True)
with r:
    st.plotly_chart(px.bar(view.groupby(["risk_level","priority"], as_index=False).size(), x="risk_level", y="size", color="priority", barmode="group", title="Risk and Priority Mix"), use_container_width=True)
    st.plotly_chart(px.timeline(releases, x_start="release_window", x_end="release_window", y="release_theme", color="status", hover_data=["planned_changes","high_risk_changes"], title="Release Calendar"), use_container_width=True)
st.dataframe(view, use_container_width=True)
