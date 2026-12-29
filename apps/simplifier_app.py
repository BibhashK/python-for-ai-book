"""Topic 55. Start it with:  streamlit run apps/simplifier_app.py"""
import streamlit as st
from brain import ask

st.title("Text simplifier")
text = st.text_area("Paste a difficult text")

if st.button("Simplify") and text:
    with st.spinner("Working..."):
        st.write(ask(f"Rewrite simply: {text}"))
