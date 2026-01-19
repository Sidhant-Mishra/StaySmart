
import streamlit as st
from database import get_connection

def dashboard_page():
    st.header("📊 Dashboard")
    conn = get_connection()
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM students")
    students = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM rooms")
    rooms = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM complaints WHERE status='Pending'")
    complaints = c.fetchone()[0]

    st.metric("Total Students", students)
    st.metric("Total Rooms", rooms)
    st.metric("Pending Complaints", complaints)
