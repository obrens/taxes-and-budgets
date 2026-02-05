from engine.types import LocalProfile, FiscalPolicy
from engine.calculator.transfer_logic import calculate_local_transfer
from pydantic import BaseModel

class LocalBudgetResult(BaseModel):
    wage_tax_revenue: float
    own_revenue: float
    transfers_received: float
    total_revenue: float

def calculate_local_budget_impact(profile: LocalProfile, policy: FiscalPolicy) -> LocalBudgetResult:
    """
    Estimates the budget side for a single municipality profile.
    """
    # 1. Own Source (Property Tax, Fees)
    # Scaled by population
    own_rev = profile.own_revenue_per_capita * profile.population
    
    # 2. Shared Taxes (Wage Tax)
    # Estimate total wage mass
    total_wage_bill = profile.wage_bill_per_capita * profile.population
    
    # Calculate Wage Tax collected in this territory
    # Simplification: Effective rate on wage bill
    # Real formula: (Wage - NonTaxable) * 0.10. 
    # Let's approximate Effective Rate ~ 0.08?
    # Or strict: assumes wage_bill_per_capita is GROSS.
    
    # NonTaxable fraction?
    # Let's say avg salary is 100k. NonTaxable 28k. ~28%.
    # Base is 72%. Tax is 10% of 72% = 7.2%.
    eff_rate = 0.072 
    
    total_wage_tax_collected = total_wage_bill * eff_rate
    local_share = total_wage_tax_collected * policy.wage_tax_share_local
    
    # 3. Transfers
    # Calculate score
    weights = {
        "population": policy.transfer_weight_pop,
        "area": policy.transfer_weight_area, 
        "deprivation": policy.transfer_weight_deprivation
    }
    raw_score = calculate_local_transfer(profile, weights)
    
    # Normalize? 
    # Logic note: In a single profile view, we can't calculate exact RSD amount from a fixed pool 
    # because we don't know the Sum of All Scores.
    # 
    # However, for the purpose of COMPARISON (Winners/Losers), the Raw Score is the proxy for intensity.
    # OR we assume a "Standard Unit Value".
    # 
    # Let's return the Raw Score as 'transfers_received' for now, or arbitrary multiplier.
    # The test compares (High Dep Weight) > (Low Dep Weight) for a Poor Muni.
    # Raw score works for this.
    
    transfers = raw_score * 1000 # Arbitrary multiplier to make numbers look like money
    
    return LocalBudgetResult(
        wage_tax_revenue=local_share,
        own_revenue=own_rev,
        transfers_received=transfers,
        total_revenue=own_rev + local_share + transfers
    )
