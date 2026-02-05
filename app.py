import streamlit as st
from ui.dashboard import render_dashboard

st.set_page_config(
    page_title="Fiscal Simulator Serbia",
    layout="wide",
    page_icon="🇷🇸"
)

if __name__ == "__main__":
    render_dashboard()
