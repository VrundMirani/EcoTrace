"""Main entry point for the EcoTrace application."""

import streamlit as st
from ecotrace import __version__

st.set_page_config(page_title="EcoTrace | Environmental Intelligence", page_icon="🌍", layout="wide")

st.title("🌍 EcoTrace")
st.subheader("Environmental Intelligence & Predictive Analytics")
st.write("A data science platform for exploring environmental data, discovering patterns, and developing predictive insights.")

st.divider()

st.markdown("### Project Overview")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Project Version", __version__)
with col2:
    st.metric("Initial Study Region", "Ahmedabad")
with col3:
    st.metric("Development Stage", "Foundation")

st.divider()

st.markdown("### Development Roadmap")
st.markdown("- **V1 — Core:** Data ingestion, validation, cleaning, and exploration.")
st.markdown("- **V2 — Analytics:** Environmental trends, statistics, and comparisons.")
st.markdown("- **V3 — Machine Learning:** Anomaly detection and forecasting.")
st.markdown("- **V4 — Intelligence:** Geospatial analysis and explainability.")
st.markdown("- **V5 — Professional Release:** Integration, testing, and reproducibility.")

st.info("EcoTrace is currently under development. Environmental datasets and analytical features will be introduced after their sources and quality are verified.")

st.caption("EcoTrace | Open-source environmental data science project | Local development")
