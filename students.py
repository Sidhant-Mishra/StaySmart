
import streamlit as st
from database import get_connection
import pandas as pd
from datetime import date

def student_page():
    st.header("👨‍🎓 Student Management")

    with st.expander("➕ Add Student"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        college = st.text_input("College")
        room = st.text_input("Room Number")
        join = st.date_input("Join Date", date.today())

        if st.button("Add Student"):
            conn = get_connection()
            c = conn.cursor()
            c.execute("INSERT INTO students VALUES (NULL,?,?,?,?,?,?)",
                      (name, email, phone, college, room, str(join)))
            conn.commit()
            st.success("Student Added")

    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students", conn)
    st.dataframe(df)
