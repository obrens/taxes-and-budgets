from ..schemas import ConsolidatedBudget

def transform_consolidate(budget: ConsolidatedBudget) -> ConsolidatedBudget:
    """
    Recalculates top-level consolidated indicators.
    Logic:
    - Consolidated Revenue = Nat Rev + Local Rev + Fund Rev - Internal Transfers
    - Consolidated Spending = Nat Spend + Local Spend + Fund Spend - Internal Transfers
    
    BUT simpler approach for Deficit:
    - Consolidated Deficit = Sum(Revenue) - Sum(Spending) (Net of transfers)
    
    Actually, the easiest way to find the Consolidated Financial Result is:
    (Nat Rev + Local Rev + Fund Rev) - (Nat Spend + Local Spend + Fund Spend)
    WHERE:
    - Nat Spend includes transfers OUT
    - Local/Fund Rev includes transfers IN
    
    So if Nat sends 100 to Local:
    - Nat Deficit worsens by 100
    - Local Deficit improves by 100
    - Consolidated Deficit change = 0
    """
    
    # Calculate separate deficits first
    budget.national.deficit = budget.national.total_revenue - budget.national.total_spending
    
    budget.local_aggregate.deficit = budget.local_aggregate.total_revenue - budget.local_aggregate.total_spending
    
    for f in budget.social_funds:
        f.deficit = f.total_revenue - f.total_spending

    # Consolidated Numbers
    # We sum up the raw totals. Since internal transfers are counted as "Spending" for Payer and "Revenue" for Payee,
    # they cancel out in the Deficit calculation.
    # Global Deficit = Sum(Deficits)
    
    global_deficit = (
        budget.national.deficit + 
        budget.local_aggregate.deficit + 
        sum(f.deficit for f in budget.social_funds)
    )
    
    # For display purposes, "Consolidated Revenue" usually excludes internal transfers
    internal_transfers = (
        budget.national.transfers_to_local_level + 
        budget.national.transfers_to_social_funds
    )
    
    raw_total_revenue = (
        budget.national.total_revenue + 
        budget.local_aggregate.total_revenue + 
        sum(f.total_revenue for f in budget.social_funds)
    )
    
    raw_total_spending = (
        budget.national.total_spending + 
        budget.local_aggregate.total_spending + 
        sum(f.total_spending for f in budget.social_funds)
    )

    budget.consolidated_deficit = global_deficit
    budget.total_consolidated_revenue = raw_total_revenue - internal_transfers
    budget.total_consolidated_spending = raw_total_spending - internal_transfers
    
    return budget
