import json
import os

DATA_DIR = "data"
COMPANIES_FILE = os.path.join(DATA_DIR, "companies.json")
BRANCHES_FILE = os.path.join(DATA_DIR, "branches.json")

def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def load_data(filepath):
    ensure_data_dir()
    if not os.path.exists(filepath):
        with open(filepath, "w") as f:
            json.dump([], f)
    with open(filepath, "r") as f:
        return json.load(f)

def save_data(filepath, data):
    ensure_data_dir()
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)

def add_company(company):
    companies = load_data(COMPANIES_FILE)
    # Check for unique contact_email
    if any(c["contact_email"] == company["contact_email"] for c in companies):
        raise ValueError("Company with this Contact Email already exists.")
    companies.append(company)
    save_data(COMPANIES_FILE, companies)

def add_branches(contact_email, branches):
    all_branches = load_data(BRANCHES_FILE)
    for branch in branches:
        branch["company_contact_email"] = contact_email
        all_branches.append(branch)
    save_data(BRANCHES_FILE, all_branches)
