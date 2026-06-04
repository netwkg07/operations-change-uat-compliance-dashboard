import streamlit as st
import plotly.express as px
from utils import load_all

st.set_page_config(page_title="Business Partner Analytics", layout="wide")
st.title("Business Partner Analytics")
data=load_all(); p=data["partners"]; changes=data["changes"]; training=data["training"]

c1,c2,c3,c4=st.columns(4)
c1.metric("Business Partners", len(p))
c2.metric("Open Requests", int(p.open_requests.sum()))
c3.metric("Implemented Changes", int(p.implemented_changes.sum()))
c4.metric("Avg Satisfaction", f"{p.avg_satisfaction_score.mean():.1f}/5")

l,r=st.columns(2)
with l:
    st.plotly_chart(px.bar(p, x="partner_name", y=["open_requests","implemented_changes"], barmode="group", title="Partner Requests and Implemented Changes"), use_container_width=True)
    st.plotly_chart(px.scatter(p, x="open_requests", y="avg_satisfaction_score", size="implemented_changes", color="support_channel", hover_name="partner_name", title="Partner Health View"), use_container_width=True)
with r:
    st.plotly_chart(px.histogram(changes, x="business_partner", color="status", title="Change Status by Business Partner"), use_container_width=True)
    st.plotly_chart(px.box(training, x="module", y="quiz_score", color="completed", title="Training Effectiveness by Module"), use_container_width=True)
st.dataframe(p, use_container_width=True)
