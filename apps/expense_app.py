"""Final project. Start it with:  streamlit run apps/expense_app.py"""
import pandas as pd
import streamlit as st
from brain import read_note
from storage import save, load

st.title("Expense assistant")
text = st.text_area("Paste notes, one currency")

if st.button("Add") and text:
    try:
        for expense in read_note(text):
            save(expense)
        st.success("Saved")
    except Exception as error:
        st.error(f"That did not work: {error}")

df = pd.DataFrame(load(), columns=[
    "item", "amount", "category"])
if not df.empty:
    st.dataframe(df)
    st.metric("Total", f"{df['amount'].sum():.2f}")
    st.bar_chart(df.groupby("category")["amount"]
                 .sum())
