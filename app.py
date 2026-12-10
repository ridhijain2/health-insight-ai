
import streamlit as st

st.set_page_config(page_title="Health Insight App", layout="wide")

st.title("🏥 Health Insight App")
st.subheader("AI Powered Healthcare Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📄 Upload Report"):
        st.success("Report Upload Screen")

with col2:
    if st.button("🤖 AI Assistant"):
        st.success("AI Assistant Opened")

with col3:
    if st.button("❤️ ECG Analyzer"):
        st.success("ECG Analyzer Opened")

col4, col5, col6 = st.columns(3)

with col4:
    if st.button("📅 Book Appointment"):
        st.success("Appointment Booking Opened")

with col5:
    if st.button("🏥 Hospitals"):
        st.success("Nearby Hospitals Opened")

with col6:
    if st.button("💊 Medicine Reminder"):
        st.success("Medicine Reminder Opened")
