def calculate_annual_income_tax(net_income: float, avg_annual_salary: float, rate_1: float = 0.10, rate_2: float = 0.15) -> float:
    """
    Calculates Serbian Annual Personal Income Tax.
    Rules:
    - Tier 1: Income > 3x Avg Salary. Rate 1 applies to (Income - 3xAvg).
    - Tier 2: Income > 6x Avg Salary. Rate 2 applies to (Income - 6xAvg).
    """
    threshold_1 = 3.0 * avg_annual_salary
    threshold_2 = 6.0 * avg_annual_salary
    
    if net_income <= threshold_1:
        return 0.0
        
    tax = 0.0
    
    # Calculate Tier 2 first (Everything above 6x)
    if net_income > threshold_2:
        surplus_2 = net_income - threshold_2
        tax += surplus_2 * rate_2
        
        # The chunk between 3x and 6x is fully taxed at Rate 1
        # (6x - 3x) = 3x range
        surplus_1_max = threshold_2 - threshold_1
        tax += surplus_1_max * rate_1
        
    else:
        # Between 3x and 6x
        surplus_1 = net_income - threshold_1
        tax += surplus_1 * rate_1
        
    return tax
