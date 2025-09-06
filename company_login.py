import streamlit as st
import json
import os

DATA_DIR = "data"
COMPANIES_FILE = os.path.join(DATA_DIR, "companies.json")

def load_companies():
    if not os.path.exists(COMPANIES_FILE):
        return []
    with open(COMPANIES_FILE, "r") as f:
        return json.load(f)

def authenticate_user(email, password):
    companies = load_companies()
    for company in companies:
        if company["contact_email"] == email and company["password"] == password:
            return company
    return None

st.title("Company Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):
    user = authenticate_user(email, password)
    if user:
        st.success(f"Welcome, {user['organization_name']}!")
    else:
        st.error("Invalid email or password.")
