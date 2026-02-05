from engine.types import PersonProfile, FiscalPolicy
from engine.calculator.tax_logic import calculate_annual_income_tax

def calculate_person_net_income(person: PersonProfile, policy: FiscalPolicy) -> float:
    """
    Calculates Annual Net Income.
    Deducts:
    - Social Contributions (Pension, Health, Unemployment) - usually shared emp/employee.
      Simplification: We treat input as Gross 1 (Bruto 1).
    - Wage Tax (10% with non-taxable base).
    - Annual Income Tax (Tiered).
    """
    if person.is_unemployed:
        return 0.0 # Simplification: No benefits modeled yet
    
    if person.is_pensioner:
        # Pensions are usually net, but if modeled as gross, they don't pay standard contributions
        # Ignoring tax for now on pensions (often tax-free up to high limit)
        return person.gross_annual_income # Placeholder
    
    # 1. Contributions ( Employee side ) - Fixed approx 19.9%
    # PIO (14%), Health (5.15%), Unemp (0.75%)
    # Let's verify specific rates or use policy if added.
    contrib_rate = 0.199 
    contributions = person.gross_annual_income * contrib_rate
    
    # 2. Wage Tax
    # Base = Gross - NonTaxable - (Gross*Rate ??? No)
    # Serbian Formula: Base = Gross - NonTaxable. Tax = Base * 10%.
    # But NonTaxable applies monthly.
    
    non_taxable_annual = policy.wage_tax_non_taxable * 12
    wage_tax_base = max(0, person.gross_annual_income - non_taxable_annual)
    wage_tax = wage_tax_base * policy.wage_tax_rate
    
    # Net Salary (Earnings) = Gross - Contrib - Wage Tax
    net_salary = person.gross_annual_income - contributions - wage_tax
    
    # 3. Annual Income Tax
    # Paid on Net Salary (technically Net + Gross 2? No, just Net Salary usually is the base for 'Godisnji Porez').
    # But strictly: Base = Net Salary - NonTaxableAmount*Months? 
    # Actually Base is Net Income - 3x Avg Gross... whatever logic we put in tax_logic.
    
    # We pass 'net_salary' to the calculator as 'net_income'
    # Avg Annual Salary needed for Threshold.
    avg_annual_salary = 1_200_000 # Hardcoded reference or from Policy?
    # Ideally should be passed in. Let's assume standard for now.
    
    annual_tax = calculate_annual_income_tax(
        net_salary, 
        avg_annual_salary, 
        rate_1=policy.annual_tax_rate_1,
        rate_2=policy.annual_tax_rate_2
    )
    
    final_net = net_salary - annual_tax
    
    return final_net
