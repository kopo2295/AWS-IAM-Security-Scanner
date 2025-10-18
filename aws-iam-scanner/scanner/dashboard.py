import streamlit as st
import json
from pathlib import Path

#load findings safely
findings_file = Path("reports/findings.json")


st.title("AWS IAM Scanner Dashboard")

if not findings_file.exists():
    st.error("Findings report not found. Please run the scanner first.")
else:
    with findings_file.open() as f:
        data = json.load(f)

    st.subheader(f"Total Issues Detected: {len(data)}")

    for item in data:
        identity = item.get("user") or item.get("role") or "Unknown Identity"
        issue = item.get("issue", "No description provided.")
        st.warning(f"{identity}: {issue}" )

