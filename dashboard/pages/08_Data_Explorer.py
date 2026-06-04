import streamlit as st
from utils import load_all

st.set_page_config(page_title="Data Explorer", layout="wide")
st.title("Data Explorer")
data = load_all()
choice = st.selectbox("Select dataset", list(data.keys()))
df = data[choice]
query = st.text_input("Search text")
if query:
    mask = df.astype(str).apply(lambda col: col.str.contains(query, case=False, na=False)).any(axis=1)
    df = df[mask]
st.write(f"Rows: {len(df)}")
st.dataframe(df, use_container_width=True)
st.download_button("Download filtered CSV", df.to_csv(index=False), file_name=f"{choice}_filtered.csv")
