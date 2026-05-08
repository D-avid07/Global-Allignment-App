import streamlit as st
import requests

st.title("🧬 Alignment Chaos Engine")

a = st.text_input("Sequence 1")
b = st.text_input("Sequence 2")

if st.button("Align Now"):
    r = requests.post("http://127.0.0.1:5000/align",
                      json={"seq1": a, "seq2": b})

    st.write("Score:", r.json()["score"])