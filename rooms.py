
import streamlit as st
import pandas as pd
from database import get_connection

def room_page():
    st.header("🏢 Room Management")

    with st.expander("➕ Add Room"):
        room = st.text_input("Room Number")
        cap = st.number_input("Capacity", 1, 10)

        if st.button("Add Room"):
            conn = get_connection()
            c = conn.cursor()
            c.execute("INSERT OR IGNORE INTO rooms VALUES (?,?,0)", (room, cap))
            conn.commit()
            st.success("Room Added")

    df = pd.read_sql("SELECT * FROM rooms", get_connection())
    df["Status"] = df.apply(lambda x: "✅ Available" if x["occupied"] < x["capacity"] else "❌ Full", axis=1)
    st.dataframe(df)
