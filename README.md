# Streamlit Order Form (Streamlit Secrets Version)

This Streamlit app collects order details and saves them directly into a Google Sheet using **Streamlit Secrets**. No local JSON file is required.

## Setup Instructions

### 1. Deploy to Streamlit Cloud
Go to https://streamlit.io and deploy your repo.

### 2. Add Secrets
In Streamlit Cloud → App Settings → Secrets, add:

```
gcp_service_account = """
{ full Google Cloud service account JSON here }
"""
spreadsheet_key = "1LX3h6APLXa9E2Vwn_6gweamkF8eNake1oq64DvuZaOQ"
```

### 3. Install dependencies locally
```
pip install -r requirements.txt
```

### 4. Run the app
```
streamlit run streamlit_order_form.py
```

You are now able to submit orders and have them automatically saved to your Google Sheet!
