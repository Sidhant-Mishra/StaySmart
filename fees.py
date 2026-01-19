
import streamlit as st
import pandas as pd
from database import get_connection
from datetime import date

def fee_page():
    st.header("💰 Fee Management")

    sid = st.number_input("Student ID", 1)
    total = st.number_input("Total Fee", 0.0)
    paid = st.number_input("Paid Amount", 0.0)
    pending = total - paid

    if st.button("Save Fee"):
        conn = get_connection()
        c = conn.cursor()
        c.execute("INSERT INTO fees VALUES (?,?,?,?,?)",
                  (sid, total, paid, pending, str(date.today())))
        conn.commit()
        st.success("Fee Updated")

    df = pd.read_sql("SELECT * FROM fees", get_connection())
    st.dataframe(df)
