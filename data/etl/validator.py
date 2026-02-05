from ..schemas import ConsolidatedBudget

def validate_budget_integrity(budget: ConsolidatedBudget) -> bool:
    """
    Checks for logical consistency.
    1. National Transfers OUT == Local/Fund Transfers IN
    2. Deficit == Revenue - Spending (within rounding error)
    """
    TOLERANCE = 1.0 # Allow small float point errors
    
    # 1. Check Transfers
    nat_out_loc = budget.national.transfers_to_local_level
    loc_in = budget.local_aggregate.transfers_from_national
    
    if abs(nat_out_loc - loc_in) > TOLERANCE:
        raise ValueError(f"Transfer Misalignment: National Sends {nat_out_loc}, Local Receives {loc_in}")
        
    nat_out_fund = budget.national.transfers_to_social_funds
    fund_in = sum(f.transfers_from_budget for f in budget.social_funds)
    
    if abs(nat_out_fund - fund_in) > TOLERANCE:
        raise ValueError(f"Transfer Misalignment: National Sends {nat_out_fund}, Funds Receive {fund_in}")

    # 2. Check Deficit Math
    # National
    calc_nat_def = budget.national.total_revenue - budget.national.total_spending
    if abs(calc_nat_def - budget.national.deficit) > TOLERANCE:
        raise ValueError("National Deficit Math Error")
        
    # Consolidated
    calc_glob_def = (budget.total_consolidated_revenue - budget.total_consolidated_spending)
    if abs(calc_glob_def - budget.consolidated_deficit) > TOLERANCE:
        raise ValueError(f"Consolidated Deficit Math Error: Calc {calc_glob_def} vs Stored {budget.consolidated_deficit}")

    return True
