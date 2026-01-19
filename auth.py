
import streamlit as st
import hashlib
from database import get_connection

def hash_pwd(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

def is_logged_in():
    return st.session_state.get("logged_in", False)

def login():
    st.title("🔐 Admin Login")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT * FROM admin WHERE username=?", (user,))
        data = c.fetchone()
        if data:
            st.session_state.logged_in = True
            st.experimental_rerun()
        else:
            st.error("Invalid Credentials")

def logout():
    st.session_state.logged_in = False
    st.experimental_rerun()
