import streamlit as st
import pandas as pd
from engine.types import PersonProfile, FiscalPolicy
from engine.scenario_manager import ScenarioManager

def render_person_view(manager: ScenarioManager, policy: FiscalPolicy):
    st.header("Micro Impact: Citizens")
    
    profiles = [
        PersonProfile(name="Manager (High Income)", gross_annual_income=7_000_000),
        PersonProfile(name="Senior Dev (Mid-High)", gross_annual_income=4_000_000),
        PersonProfile(name="Average Worker", gross_annual_income=1_400_000),
        PersonProfile(name="Min Wage Worker", gross_annual_income=600_000),
        # Pensioner?
    ]
    
    results = manager.run_micro_person_simulation(profiles, policy)
    
    data = []
    for p in profiles:
        net = results[p.name]
        effective_tax_rate = 1.0 - (net / p.gross_annual_income) if p.gross_annual_income > 0 else 0.0
        
        data.append({
            "Persona": p.name,
            "Gross Income": p.gross_annual_income,
            "Net Income": net,
            "Effective Tax Burden %": effective_tax_rate * 100
        })
        
    df = pd.DataFrame(data)
    
    st.dataframe(df.style.format({
        "Gross Income": "{:,.0f}",
        "Net Income": "{:,.0f}",
        "Effective Tax Burden %": "{:.1f}%"
    }))
    
    st.caption("Includes Social Contributions + Wage Tax + Annual Income Tax")
