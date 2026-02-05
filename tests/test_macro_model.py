import pytest
from engine.macro_model import MacroFiscalModel
from engine.types import FiscalPolicy
from data.schemas import ConsolidatedBudget

# Mock Budget Data for Testing
@pytest.fixture
def mock_budget():
    from data.etl.composer import compose_latest_reliable
    from data.etl.transformers import transform_consolidate
    b = compose_latest_reliable()
    return transform_consolidate(b)

def test_vat_change_impact(mock_budget):
    """
    Scenario: Increase VAT rate from 20% to 22%.
    Expectation: Total Revenue increases.
    """
    policy_base = FiscalPolicy(vat_standard_rate=0.20)
    model = MacroFiscalModel(mock_budget)
    
    result_base = model.run_simulation(policy_base)
    
    policy_high = FiscalPolicy(vat_standard_rate=0.22)
    result_high = model.run_simulation(policy_high)
    
    # Revenue should be higher
    assert result_high.total_consolidated_revenue > result_base.total_consolidated_revenue

def test_transfer_neutrality(mock_budget):
    """
    Scenario: Increase Transfers to Local by 10 billion.
    Expectation: 
    - National Deficit WORSENS.
    - Local Deficit IMPROVES.
    - Consolidated Deficit UNCHANGED (Net Zero).
    """
    policy_base = FiscalPolicy(transfer_pool_total=60_000_000_000)
    model = MacroFiscalModel(mock_budget)
    res_base = model.run_simulation(policy_base)
    
    policy_high = FiscalPolicy(transfer_pool_total=70_000_000_000) # +10bn
    res_high = model.run_simulation(policy_high)
    
    # Check Net Zero on Global Level
    # Note: floating point tolerance needed
    assert abs(res_high.consolidated_deficit - res_base.consolidated_deficit) < 1.0
    
    # Check Shift
    assert res_high.national.deficit < res_base.national.deficit # Nat deficit worsens (becomes more negative)
    assert res_high.local_aggregate.deficit > res_base.local_aggregate.deficit # Local deficit improves (becomes less negative/positive)

def test_wage_tax_split(mock_budget):
    """
    Scenario: Change Wage Tax Share for Locals from 77% to 50%.
    Expectation:
    - National Revenue INCREASES.
    - Local Revenue DECREASES.
    """
    model = MacroFiscalModel(mock_budget)

    policy_base = FiscalPolicy(wage_tax_share_local=0.77)
    res_base = model.run_simulation(policy_base)
    
    policy_low = FiscalPolicy(wage_tax_share_local=0.50)
    res_low = model.run_simulation(policy_low)
    
    # Find the Wage Tax line in National Revenue
    nat_rev_base = next(r.amount for r in res_base.national.revenues if "National Share" in r.label)
    nat_rev_low = next(r.amount for r in res_low.national.revenues if "National Share" in r.label)
    
    assert nat_rev_low > nat_rev_base # National gets more
    
    # Local
    loc_rev_base = next(r.amount for r in res_base.local_aggregate.revenues if "Wage Tax Share" in r.label)
    loc_rev_low = next(r.amount for r in res_low.local_aggregate.revenues if "Wage Tax Share" in r.label)
    
    assert loc_rev_low < loc_rev_base # Local gets less
