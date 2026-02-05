import pytest
from engine.types import FiscalPolicy, LocalProfile
# Missing imports (modules to be implemented)
# from engine.micro_model_person import PersonModel
# from engine.micro_model_local import LocalModel

def test_person_tax_impact():
    from engine.micro_model_person import calculate_person_net_income, PersonProfile
    
    # Rich Person: 7M Annual Income (Avg Salary ~1.2M)
    # Threshold 3x = 3.6M. Must ensure Net > 3.6M.
    rich_person = PersonProfile(gross_annual_income=7_000_000)
    
    # Policy A: 10% Annual Tax
    policy_a = FiscalPolicy(annual_tax_rate_1=0.10)
    net_a = calculate_person_net_income(rich_person, policy_a)
    
    # Policy B: 20% Annual Tax
    policy_b = FiscalPolicy(annual_tax_rate_1=0.20)
    net_b = calculate_person_net_income(rich_person, policy_b)
    
    # Higher tax -> Lower net income
    assert net_b < net_a

def test_local_transfer_winners():
    from engine.micro_model_local import calculate_local_budget_impact
    
    # Setup Profiles
    city = LocalProfile(
        name="Big City", 
        population=1_000_000, 
        deprivation_index=0.1, 
        own_revenue_per_capita=30_000, 
        wage_bill_per_capita=100_000 # High wage base
    )
    rural = LocalProfile(
        name="Rural", 
        population=10_000, 
        deprivation_index=0.9, 
        own_revenue_per_capita=5_000, 
        wage_bill_per_capita=30_000 # Low wage base
    )
    
    # Scenario: High Deprivation Weight
    policy_poor_favored = FiscalPolicy(
        transfer_weight_pop=0.1, 
        transfer_weight_deprivation=0.9,
        wage_tax_share_local=0.77
    )
    
    city_res = calculate_local_budget_impact(city, policy_poor_favored)
    rural_res = calculate_local_budget_impact(rural, policy_poor_favored)
    
    # Just verify mechanics run. 
    # Real test: Compare against Population favored policy
    
    policy_pop_favored = FiscalPolicy(
        transfer_weight_pop=0.9,
        transfer_weight_deprivation=0.1,
        wage_tax_share_local=0.77
    )
    
    rural_res_pop = calculate_local_budget_impact(rural, policy_pop_favored)
    
    # Rural should get LESS revenue when Deprivation weight is dropped 
    # (assuming fixed pool, but here we calculate raw transfer share intensity)
    
    # Let's check transfer_revenue specifically
    assert rural_res.transfers_received > rural_res_pop.transfers_received
