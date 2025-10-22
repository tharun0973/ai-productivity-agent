import streamlit as st
import requests

st.title("🧠 AI Productivity Agent")

if st.button("🗓️ Plan My Day"):
    response = requests.get("http://localhost:8000/plan")
    st.success(response.json()["plan"])

if st.button("📩 Summarize Emails"):
    response = requests.get("http://localhost:8000/summarize")
    st.success(response.json()["summary"])

if st.button("📝 Take Notes"):
    response = requests.get("http://localhost:8000/note")
    st.success(response.json()["note"])
