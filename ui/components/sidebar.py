import streamlit as st
from engine.types import FiscalPolicy
from engine.scenario_manager import SimulationMode

def render_sidebar():
    st.sidebar.header("🔧 Simulation Controls")
    
    # Mode Selection
    mode_options = {
        "Dataset A: Latest Reliable": SimulationMode.RELIABLE.name,
        "Dataset B: Vision 2027": SimulationMode.VISION_2027.name
    }
    
    selected_label = st.sidebar.selectbox("Select Baseline Data", list(mode_options.keys()))
    selected_mode = mode_options[selected_label]
    
    st.sidebar.markdown("---")
    
    # 1. Tax Policy
    st.sidebar.subheader("Tax Revenues")
    
    vat_rate = st.sidebar.slider("VAT Rate (%)", 15.0, 30.0, 20.0, 0.5) / 100.0
    wage_tax_share = st.sidebar.slider("Local Share of Wage Tax (%)", 50.0, 100.0, 77.0, 1.0) / 100.0
    
    st.sidebar.markdown("**Annual Income Tax (Progressive)**")
    annual_rate_1 = st.sidebar.number_input("Tier 1 Rate (>3x Avg)", 0.05, 0.30, 0.10, 0.01)
    annual_rate_2 = st.sidebar.number_input("Tier 2 Rate (>6x Avg)", 0.10, 0.50, 0.15, 0.01)
    
    st.sidebar.markdown("---")
    
    # 2. Transfers
    st.sidebar.subheader("Transfers & Equalization")
    
    transfer_pool = st.sidebar.number_input(
        "Total Transfer Pool (RSD)", 
        min_value=0.0, 
        max_value=200_000_000_000.0,
        value=60_000_000_000.0,
        step=1_000_000_000.0,
        format="%f"
    )
    
    # Weights for Formula
    st.sidebar.markdown("**Formula Weights**")
    w_pop = st.sidebar.slider("Weight: Population", 0.0, 1.0, 0.4, 0.1)
    w_dep = st.sidebar.slider("Weight: Deprivation", 0.0, 1.0, 0.5, 0.1)
    w_area = st.sidebar.slider("Weight: Area", 0.0, 1.0, 0.1, 0.1)
    
    # Normalize weights? Or just pass raw
    # Logic in calculator doesn't enforce sum=1.0, but UI implication usually implies it.
    # We pass raw to let user fiddle freely.
    
    policy = FiscalPolicy(
        vat_standard_rate=vat_rate,
        wage_tax_share_local=wage_tax_share,
        annual_tax_rate_1=annual_rate_1,
        annual_tax_rate_2=annual_rate_2,
        transfer_pool_total=transfer_pool,
        transfer_weight_pop=w_pop,
        transfer_weight_deprivation=w_dep,
        transfer_weight_area=w_area
    )
    
    return selected_mode, policy
