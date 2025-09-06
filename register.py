import streamlit as st
from data_storage import add_company, add_branches

st.title("Company Registration")

if "step" not in st.session_state:
    st.session_state.step = 1
if "registration_data" not in st.session_state:
    st.session_state.registration_data = {}

def company_registration():
    with st.form("registration_form"):
        contact_name = st.text_input("Contact Name")
        contact_email = st.text_input("Contact Email (This will be your User ID)")
        contact_number = st.text_input("Contact Number")
        organization_name = st.text_input("Organisation Name")
        organization_email = st.text_input("Organisation Email (Optional)")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")

        submitted = st.form_submit_button("Next: Branch Setup")

        if submitted:
            if not (contact_name and contact_email and contact_number and organization_name and password and confirm_password):
                st.error("Please fill in all required fields.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            else:
                st.session_state.registration_data = {
                    "contact_name": contact_name,
                    "contact_email": contact_email.strip(),
                    "contact_number": contact_number,
                    "organization_name": organization_name,
                    "organization_email": organization_email,
                    "password": password,
                }
                st.session_state.step = 2

def branch_setup():
    st.subheader("Branch Setup")

    branch_type = st.radio("Select Branch Type", ("Single Branch", "Multiple Branches"))

    branches = []
    if branch_type == "Single Branch":
        st.subheader("Branch Details")
        branch_name = st.text_input("Branch Name")
        branch_location = st.text_input("Branch Location")
        branch_review_link = st.text_input("Branch Review Link")
        branch_contact_no = st.text_input("Branch Contact Number")
        branches.append({
            "name": branch_name,
            "location": branch_location,
            "review_link": branch_review_link,
            "contact_no": branch_contact_no,
        })
    else:
        num_branches = st.number_input("Number of Branches", min_value=2, step=1)
        for i in range(1, int(num_branches)+1):
            st.subheader(f"Branch {i} Details")
            branch_name = st.text_input(f"Branch {i} Name", key=f"bname_{i}")
            branch_location = st.text_input(f"Branch {i} Location", key=f"bloc_{i}")
            branch_review_link = st.text_input(f"Branch {i} Review Link", key=f"breview_{i}")
            branch_contact_no = st.text_input(f"Branch {i} Contact Number", key=f"bcontact_{i}")
            branches.append({
                "name": branch_name,
                "location": branch_location,
                "review_link": branch_review_link,
                "contact_no": branch_contact_no,
            })

    if st.button("Complete Registration"):
        missing_branch_info = False
        for idx, branch in enumerate(branches, 1):
            if not all(branch.values()):
                st.error(f"Please fill in all details for Branch {idx}.")
                missing_branch_info = True
                break

        if not missing_branch_info:
            try:
                add_company(st.session_state.registration_data)
                add_branches(st.session_state.registration_data["contact_email"], branches)
                st.success(f"Company '{st.session_state.registration_data['organization_name']}' registered successfully with {len(branches)} branch(es)!")
                st.session_state.step = 1
                st.session_state.registration_data = {}
            except ValueError as ve:
                st.error(str(ve))
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")

if st.session_state.step == 1:
    company_registration()
elif st.session_state.step == 2:
    branch_setup()
