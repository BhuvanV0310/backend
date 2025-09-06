import streamlit as st
from sidebar import render_sidebar
import json
import os

DATA_DIR = "data"
COMPANIES_FILE = os.path.join(DATA_DIR, "companies.json")
BRANCHES_FILE = os.path.join(DATA_DIR, "branches.json")

def load_companies():
    if not os.path.exists(COMPANIES_FILE):
        return []
    with open(COMPANIES_FILE, "r") as f:
        return json.load(f)

def load_branches():
    if not os.path.exists(BRANCHES_FILE):
        return []
    with open(BRANCHES_FILE, "r") as f:
        return json.load(f)

def authenticate_user(email, password):
    companies = load_companies()
    for company in companies:
        if company["contact_email"] == email and company["password"] == password:
            return company
    return None

def main():
    st.title("Company Portal")

    if "user" not in st.session_state:
        st.session_state.user = None

    if st.session_state.user is None:
        with st.form("login_form"):
            email = st.text_input("Email").strip()
            password = st.text_input("Password", type="password").strip()
            submitted = st.form_submit_button("Login")

            if submitted:
                user = authenticate_user(email, password)
                if user:
                    st.session_state.user = user
                    st.success(f"Welcome, {user['organization_name']}!")
                else:
                    st.error("Invalid email or password.")
    else:
        render_sidebar(st.session_state.user)

        st.header("Dashboard")

        branches = load_branches()
        user_branches = [b for b in branches if b.get("company_contact_email") == st.session_state.user["contact_email"]]

        if user_branches:
            st.subheader("Your Branches")
            for idx, branch in enumerate(user_branches, 1):
                st.markdown(f"### Branch {idx}: {branch['name']}")
                st.write(f"Location: {branch['location']}")
                st.write(f"Review Link: {branch['review_link']}")
                st.write(f"Contact Number: {branch['contact_no']}")
        else:
            st.info("You have no branches registered.")

if __name__ == "__main__":
    main()
