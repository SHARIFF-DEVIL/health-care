import streamlit as st
import pandas as pd
from utils.auth import authenticate

st.set_page_config(page_title="Blockchain Healthcare Dashboard", layout="wide")
st.title("🩺 Blockchain in Healthcare Dashboard")

if 'user' not in st.session_state:
    st.session_state.user = None

# Login form
if not st.session_state.user:
    with st.form("login_form"):
        st.subheader("🔐 Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            user = authenticate(username, password)
            if user:
                st.success(f"Welcome, {user['username']}!")
                st.session_state.user = user
            else:
                st.error("Invalid credentials")

# After login
else:
    user = st.session_state.user
    st.sidebar.write(f"Logged in as: **{user['username']}** ({user['role']})")
    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.experimental_rerun()

    role = user['role']

    if role == 'admin':
        st.subheader("📄 All Transaction Logs")
        tx_data = pd.read_csv("data/transactions.csv")
        st.dataframe(tx_data)

    elif role == 'doctor1':
        st.subheader("🧑‍⚕️ Patient Vitals Overview")
        vitals = pd.read_csv("data/doc1.csv")
        st.dataframe(vitals)

    elif role == 'doctor2':
        st.subheader("🧑‍⚕️ Patient Vitals Overview")
        vitals = pd.read_csv("data/doc2.csv")
        st.dataframe(vitals)

    elif role == 'patient':
        st.subheader("📋 Your Health Details")
        vitals = pd.read_csv("data/vitals.csv")
        patient_data = vitals[vitals['Patient ID'] == user['patient_id']]
        if not patient_data.empty:
            st.table(patient_data)
        else:
            st.warning("No records found for your ID.")

        st.subheader("📜 Your Transaction Logs")
        tx_data = pd.read_csv("data/transactions.csv")
        tx_filtered = tx_data[tx_data['Patient ID'] == user['patient_id']]
        st.dataframe(tx_filtered)

    else:
        st.error("Unknown role. Please contact admin.")
