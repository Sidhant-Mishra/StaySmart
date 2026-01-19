
import streamlit as st
from auth import login, logout, is_logged_in
from database import init_db
from students import student_page
from rooms import room_page
from fees import fee_page
from complaints import complaint_page
from dashboard import dashboard_page

st.set_page_config(page_title="StaySmart", layout="wide")
init_db()

if not is_logged_in():
    login()
else:
    st.sidebar.title("🏠 StaySmart")
    menu = st.sidebar.radio("Navigation", 
        ["Dashboard", "Students", "Rooms", "Fees", "Complaints", "Logout"])

    if menu == "Dashboard":
        dashboard_page()
    elif menu == "Students":
        student_page()
    elif menu == "Rooms":
        room_page()
    elif menu == "Fees":
        fee_page()
    elif menu == "Complaints":
        complaint_page()
    elif menu == "Logout":
        logout()
