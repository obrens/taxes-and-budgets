import streamlit as st
from engine.scenario_manager import ScenarioManager
from ui.components.sidebar import render_sidebar
from ui.views.macro_view import render_macro_view
from ui.views.local_view import render_local_view
from ui.views.person_view import render_person_view

def render_dashboard():
    st.title("🇷🇸 Serbian Fiscal Policy Simulator")
    
    # Initialize Engine
    if 'manager' not in st.session_state:
        st.session_state.manager = ScenarioManager()
    
    manager = st.session_state.manager
    
    # Sidebar Controls
    mode_name, policy = render_sidebar()
    
    # Run Macro Simulation
    try:
        simulated_budget = manager.run_macro_simulation(mode_name, policy)
    except Exception as e:
        st.error(f"Simulation Error: {e}")
        return

    # Tabs for different perspectives
    tab_macro, tab_local, tab_person = st.tabs(["🏛️ Macro (National)", "🏙️ Local (Muni)", "👤 Citizens (Micro)"])
    
    with tab_macro:
        render_macro_view(simulated_budget)
        
    with tab_local:
        render_local_view(manager, policy)
        
    with tab_person:
        render_person_view(manager, policy)
