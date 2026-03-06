import streamlit as st
import json
import os

st.title("Clara AI Agent Configuration Viewer")

accounts = os.listdir("outputs/accounts")

selected = st.selectbox("Select Account", accounts)

v1_path = f"outputs/accounts/{selected}/v1/memo.json"
v2_path = f"outputs/accounts/{selected}/v2/memo.json"

with open(v1_path) as f:
    v1 = json.load(f)

with open(v2_path) as f:
    v2 = json.load(f)

st.subheader("Version Comparison")

for key in v1:

    if v1.get(key) != v2.get(key):

        st.write(f"### {key}")
        col1, col2 = st.columns(2)

        with col1:
            st.write("v1")
            st.write(v1.get(key))

        with col2:
            st.write("v2")
            st.write(v2.get(key))

st.subheader("Full v2 Memo")
st.json(v2)