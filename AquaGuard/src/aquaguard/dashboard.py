from __future__ import annotations
import streamlit as st
import requests
import pandas as pd
from sqlmodel import select
from .store import fetch_recent

st.set_page_config(page_title="AquaGuard Dashboard", layout="wide")
st.title("AquaGuard — Water Quality Dashboard")

with st.sidebar:
    st.markdown("### Input a sample reading")
    temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 12.0, 0.1)
    ph = st.number_input("pH", 0.0, 14.0, 7.2, 0.1)
    turbidity = st.number_input("Turbidity (NTU)", 0.0, 50.0, 1.2, 0.1)
    conductivity = st.number_input("Conductivity (µS/cm)", 0.0, 2000.0, 250.0, 1.0)
    dissolved_oxygen = st.number_input("Dissolved Oxygen (mg/L)", 0.0, 20.0, 8.0, 0.1)
    if st.button("Predict via API"):
        payload = {
            "temperature": temperature, "ph": ph, "turbidity": turbidity,
            "conductivity": conductivity, "dissolved_oxygen": dissolved_oxygen
        }
        try:
            r = requests.post("http://localhost:8000/predict", json=payload, timeout=5)
            if r.ok:
                st.success(r.json())
            else:
                st.error(f"API error: {r.status_code} {r.text}")
        except Exception as e:
            st.error(f"Could not reach API: {e}")

st.markdown("### Recent Inferences (SQLite)")
rows = fetch_recent(100)
if rows:
    df = pd.DataFrame([r.dict() for r in rows])
    st.dataframe(df, use_container_width=True)
else:
    st.info("No inferences logged yet. Use the sidebar to send one.")
