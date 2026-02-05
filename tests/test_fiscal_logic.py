import pytest
from engine.calculator.tax_logic import calculate_annual_income_tax
from engine.calculator.transfer_logic import calculate_local_transfer
from engine.types import LocalProfile

# --- 1. Annual Income Tax Tests ---

def test_annual_tax_below_threshold():
    """
    Income below 3x Avg Salary should pay 0 annual tax.
    Avg Salary = 100k RSD/month -> 1.2m/year. 
    Threshold = 3.6m.
    Income = 3.0m. Tax = 0.
    """
    avg_annual_salary = 1_200_000
    net_income = 3_000_000
    
    tax = calculate_annual_income_tax(net_income, avg_annual_salary)
    assert tax == 0.0

def test_annual_tax_tier_1():
    """
    Income between 3x and 6x Avg Salary pays 10% on surplus.
    Threshold 1 = 3.6m.
    Income = 4.6m (Surplus 1.0m).
    Tax = 10% of 1.0m = 100k.
    """
    avg_annual_salary = 1_200_000
    net_income = 4_600_000
    
    tax = calculate_annual_income_tax(net_income, avg_annual_salary)
    assert tax == 100_000.0

def test_annual_tax_tier_2():
    """
    Income above 6x Avg Salary.
    Threshold 1 = 3.6m. Threshold 2 = 7.2m.
    Income = 8.2m.
    Tier 1 Surplus = (7.2m - 3.6m) = 3.6m * 10% = 360k.
    Tier 2 Surplus = (8.2m - 7.2m) = 1.0m * 15% = 150k.
    Total Tax = 510k.
    """
    avg_annual_salary = 1_200_000 # 3x=3.6m, 6x=7.2m
    net_income = 8_200_000
    
    tax = calculate_annual_income_tax(net_income, avg_annual_salary)
    assert tax == 510_000.0 # 360k + 150k

# --- 2. Transfer Formula Tests ---

def test_transfer_equalization_logic():
    """
    Given a fixed bucket of transfers (e.g. 10 billion RSD),
    and a strictly 'Equalization' focused formula (100% Deprivation),
    Rural (High Deprivation) should receive significantly more per capita than Big City.
    """
    big_city = LocalProfile(name="City", population=1_000_000, deprivation_index=0.1) # Rich
    rural_muni = LocalProfile(name="Rural", population=10_000, deprivation_index=0.9) # Poor
    
    total_transfer_pool = 1_000_000_000 # 1 Billion RSD
    
    # Formula: 0% Pop, 0% Area, 100% Deprivation
    # This is a synthetic test for the logic function
    # In reality we distribute to ALL munis, but here we test the relative score logic
    
    score_city = (0.1 * 1.0) # Raw dep index
    score_rural = (0.9 * 1.0)
    
    # Just verify the logic favors the poor profile
    # We expect the calculator to return a 'score' which determines share
    
    # Let's mock the calculator signature: 
    # calculate_transfer_share(profile, weights) -> float (normalized score)
    
    weights = {"population": 0.0, "area": 0.0, "deprivation": 1.0}
    
    city_share = calculate_local_transfer(big_city, weights)
    rural_share = calculate_local_transfer(rural_muni, weights)
    
    assert rural_share > city_share
