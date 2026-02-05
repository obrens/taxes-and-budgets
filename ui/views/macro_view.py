import streamlit as st
import plotly.graph_objects as go
from data.schemas import ConsolidatedBudget

def format_rsd(value):
    return f"{value:,.0f} RSD"

def render_macro_view(budget: ConsolidatedBudget):
    st.header(f"Macro Fiscal Impact ({budget.year})")
    
    # Top Level Metrics
    col1, col2, col3 = st.columns(3)
    
    col1.metric("Consolidated Revenue", format_rsd(budget.total_consolidated_revenue))
    col2.metric("Consolidated Spending", format_rsd(budget.total_consolidated_spending))
    
    deficit_color = "inverse" if budget.consolidated_deficit < 0 else "normal"
    col3.metric("Fiscal Balance (Deficit)", format_rsd(budget.consolidated_deficit), delta_color=deficit_color)
    
    st.markdown("---")
    
    # Deficit Breakdown Chart
    st.subheader("Deficit Contributors")
    
    sectors = ["National", "Local Aggregate", "Social Funds"]
    deficits = [
        budget.national.deficit,
        budget.local_aggregate.deficit,
        sum(f.deficit for f in budget.social_funds)
    ]
    
    fig = go.Figure(go.Bar(
        x=sectors,
        y=deficits,
        marker_color=['#1f77b4', '#ff7f0e', '#2ca02c']
    ))
    fig.update_layout(title="Fiscal Balance by Sector", yaxis_title="RSD (Surplus/Deficit)")
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed Tables
    with st.expander("See Detailed National Budget"):
        st.table([
            {"Item": r.label, "Amount": format_rsd(r.amount)} 
            for r in budget.national.revenues
        ])
    
    with st.expander("See Detailed Local Aggregate"):
        st.table([
             {"Item": r.label, "Amount": format_rsd(r.amount)} 
            for r in budget.local_aggregate.revenues
        ])
