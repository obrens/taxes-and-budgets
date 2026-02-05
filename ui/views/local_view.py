import streamlit as st
import pandas as pd
from engine.types import LocalProfile, FiscalPolicy
from engine.scenario_manager import ScenarioManager

def render_local_view(manager: ScenarioManager, policy: FiscalPolicy):
    st.header("Micro Impact: Local Governments")
    
    # Define Profiles
    # TODO: Load these from a config file or define generically
    profiles = [
        LocalProfile(name="Belgrade (Proxy)", population=1_700_000, deprivation_index=0.0, own_revenue_per_capita=60_000, wage_bill_per_capita=140_000),
        LocalProfile(name="Medium Town", population=80_000, deprivation_index=0.4, own_revenue_per_capita=15_000, wage_bill_per_capita=80_000),
        LocalProfile(name="Rural Muni", population=15_000, deprivation_index=0.9, own_revenue_per_capita=4_000, wage_bill_per_capita=40_000),
    ]
    
    results = manager.run_micro_local_simulation(profiles, policy)
    
    # Create Comparison Dataframe
    data = []
    for p in profiles:
        res = results[p.name]
        data.append({
            "Municipality": p.name,
            "Own Revenue": res.own_revenue,
            "Shared Taxes": res.wage_tax_revenue,
            "Transfers": res.transfers_received,
            "Total Revenue": res.total_revenue,
            "Rev Per Capita": res.total_revenue / p.population
        })
        
    df = pd.DataFrame(data)
    
    st.dataframe(df.style.format({
        "Own Revenue": "{:,.0f}",
        "Shared Taxes": "{:,.0f}",
        "Transfers": "{:,.0f}",
        "Total Revenue": "{:,.0f}",
        "Rev Per Capita": "{:,.0f}"
    }))
    
    st.bar_chart(df.set_index("Municipality")[["Own Revenue", "Shared Taxes", "Transfers"]])
