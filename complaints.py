
import streamlit as st
import pandas as pd
from database import get_connection
from datetime import date

def complaint_page():
    st.header("🛠️ Complaints")

    with st.expander("➕ New Complaint"):
        cat = st.selectbox("Category", ["Electricity", "Water", "Cleanliness", "Other"])
        desc = st.text_area("Description")
        if st.button("Submit"):
            conn = get_connection()
            c = conn.cursor()
            c.execute("INSERT INTO complaints VALUES (NULL,?,?,?,?)",
                      (cat, desc, str(date.today()), "Pending"))
            conn.commit()
            st.success("Complaint Submitted")

    df = pd.read_sql("SELECT * FROM complaints", get_connection())
    st.dataframe(df)
