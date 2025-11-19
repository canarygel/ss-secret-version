import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
import json

# ---------------------------
# Google Sheets Setup (Streamlit Secrets Version)
# ---------------------------
scope = [
    'https://spreadsheets.google.com/feeds',
    'https://www.googleapis.com/auth/drive'
]

# Load credentials from Streamlit Secrets
gcp_info = json.loads(st.secrets["gcp_service_account"])
credentials = Credentials.from_service_account_info(gcp_info, scopes=scope)
client = gspread.authorize(credentials)

# Get spreadsheet
sheet_key = st.secrets["spreadsheet_key"]
sheet = client.open_by_key(sheet_key).sheet1

# ---------------------------
# Streamlit Form UI
# ---------------------------
st.title("Order Form")
st.write("Please fill out the details below:")

with st.form("order_form"):
    delivery_date = st.date_input("Delivery Date")
    contact_person = st.text_input("Contact Person")
    contact_number = st.text_input("Contact Number")
    email = st.text_input("Email")
    address1 = st.text_input("Address Line 1")
    address2 = st.text_input("Address Line 2")
    suburb = st.text_input("Suburb")
    state = st.text_input("State")
    postcode = st.text_input("Postcode")
    country = st.text_input("Country")
    order_product = st.text_area("Order/Product")
    special_requests = st.text_area("Special Requests")

    payment_status = st.selectbox(
        "Has payment been made yet?",
        ["Invoiced", "Not Paid", "Paid", "PO"]
    )

    submitted = st.form_submit_button("Submit Order")

# ---------------------------
# Save to Google Sheet
# ---------------------------
if submitted:
    row = [
        str(delivery_date),
        contact_person,
        contact_number,
        email,
        address1,
        address2,
        suburb,
        state,
        postcode,
        country,
        order_product,
        special_requests,
        payment_status
    ]

    sheet.append_row(row)
    st.success("Order submitted and saved to Google Sheets!")