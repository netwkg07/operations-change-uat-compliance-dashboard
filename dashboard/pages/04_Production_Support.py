import streamlit as st
import plotly.express as px
from utils import load_all

st.set_page_config(page_title="Production Support", layout="wide")
st.title("Production Support Dashboard")
data=load_all(); inc=data["incidents"]

sla = (inc.sla_met == "Yes").mean()*100
open_count = inc.status.isin(["Open","In Progress"]).sum()
avg_res = inc.resolution_hours.mean()
kb = (inc.kb_article_created=="Yes").sum()

c1,c2,c3,c4=st.columns(4)
c1.metric("Total Incidents", len(inc))
c2.metric("Open/In Progress", int(open_count))
c3.metric("SLA Compliance", f"{sla:.1f}%")
c4.metric("KB Articles Created", int(kb))

l,r=st.columns(2)
with l:
    st.plotly_chart(px.histogram(inc, x="priority", color="sla_met", title="Incidents by Priority and SLA"), use_container_width=True)
    st.plotly_chart(px.box(inc, x="priority", y="resolution_hours", color="priority", title="Resolution Hours by Priority"), use_container_width=True)
with r:
    st.plotly_chart(px.bar(inc.groupby("category", as_index=False).size().sort_values("size", ascending=False), x="category", y="size", title="Incident Categories"), use_container_width=True)
    st.plotly_chart(px.treemap(inc, path=["root_cause","category","priority"], title="Root Cause Distribution"), use_container_width=True)
st.dataframe(inc, use_container_width=True)
