import streamlit as st
import plotly.express as px
from utils import load_all

st.set_page_config(page_title="UAT & Defects", layout="wide")
st.title("UAT & Defects Dashboard")
data=load_all(); uat=data["uat"]; defects=data["defects"]; changes=data["changes"]

completed = uat.status.isin(["Pass","Fail","Retest Pass"]).sum()
passed = uat.status.isin(["Pass","Retest Pass"]).sum()
blocked = (uat.status == "Blocked").sum()
open_defects = defects.status.isin(["Open","In Progress"]).sum() if not defects.empty else 0

c1,c2,c3,c4=st.columns(4)
c1.metric("UAT Cases", len(uat))
c2.metric("Pass Rate", f"{passed/completed*100:.1f}%" if completed else "0%")
c3.metric("Blocked Cases", int(blocked))
c4.metric("Open Defects", int(open_defects))

l,r=st.columns(2)
with l:
    st.plotly_chart(px.histogram(uat, x="status", color="business_area", title="UAT Status by Business Area"), use_container_width=True)
    st.plotly_chart(px.bar(uat.groupby("tested_by", as_index=False).size(), x="tested_by", y="size", title="UAT Cases by Tester"), use_container_width=True)
with r:
    if not defects.empty:
        st.plotly_chart(px.histogram(defects, x="severity", color="status", title="Defect Severity by Status"), use_container_width=True)
        st.plotly_chart(px.treemap(defects, path=["root_cause","severity","status"], title="Defect Root Cause Treemap"), use_container_width=True)
st.dataframe(uat.merge(changes[["change_id","request_type","product_line","risk_level"]], on="change_id", how="left"), use_container_width=True)
