from .extractors import (
    extract_national_budget_2026_estimates,
    extract_local_aggregates_2023,
    extract_social_funds_2024
)
from ..schemas import (
    ConsolidatedBudget, NationalBudget, LocalBudgetAggregate, SocialFundBudget,
    RevenueItem, SpendingItem
)

def compose_latest_reliable() -> ConsolidatedBudget:
    """
    Orchestrates the creation of the 'Dataset A' (Composite Reliable).
    Assembles National (2026), Local (2023 agg), and Funds (2024).
    """
    nat_data = extract_national_budget_2026_estimates()
    loc_data = extract_local_aggregates_2023()
    fund_data = extract_social_funds_2024()
    
    # Transform National
    national_budget = NationalBudget(
        revenues=[RevenueItem(**r) for r in nat_data["revenues"]],
        spending=[SpendingItem(**s) for s in nat_data["spending"]],
        total_revenue=sum(r["amount"] for r in nat_data["revenues"]),
        total_spending=sum(s["amount"] for s in nat_data["spending"]) + nat_data["transfers_to_local"] + nat_data["transfers_to_funds"],
        deficit=0.0, # Calculated later in transformer
        transfers_to_local_level=nat_data["transfers_to_local"],
        transfers_to_social_funds=nat_data["transfers_to_funds"]
    )
    national_budget.deficit = national_budget.total_revenue - national_budget.total_spending

    # Transform Local
    local_budget = LocalBudgetAggregate(
        revenues=[RevenueItem(**r) for r in loc_data["revenues"]],
        spending=[SpendingItem(**s) for s in loc_data["spending"]],
        total_revenue=sum(r["amount"] for r in loc_data["revenues"]) + loc_data["transfers_from_national"],
        total_spending=sum(s["amount"] for s in loc_data["spending"]),
        deficit=0.0,
        transfers_from_national=loc_data["transfers_from_national"], # Should match national["transfers_to_local"]
        share_of_wage_tax=0.77 # Default legal assumption
    )
    local_budget.deficit = local_budget.total_revenue - local_budget.total_spending

    # Transform Funds
    funds = []
    for name, data in fund_data.items():
        funds.append(SocialFundBudget(
            fund_name=name,
            revenues=[RevenueItem(**r) for r in data["revenues"]],
            spending=[SpendingItem(**s) for s in data["spending"]],
            total_revenue=sum(r["amount"] for r in data["revenues"]) + data["transfers_from_budget"],
            total_spending=sum(s["amount"] for s in data["spending"]),
            deficit=0.0,
            transfers_from_budget=data["transfers_from_budget"]
        ))

    # Compose Consolidated
    # Note: Consolidated deficit logic will be properly handled in transformers.py
    # Here we just assemble the raw parts.
    
    return ConsolidatedBudget(
        year=2026,
        dataset_type="reliable",
        national=national_budget,
        local_aggregate=local_budget,
        social_funds=funds,
        total_consolidated_revenue=0.0, # Placeholder
        total_consolidated_spending=0.0, # Placeholder
        consolidated_deficit=0.0, # Placeholder
        gdp_estimate=9_500_000_000_000, # ~80bn EUR
        public_debt_estimate=4_800_000_000_000 # ~50% GDP
    )
