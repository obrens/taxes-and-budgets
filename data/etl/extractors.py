from typing import Dict, Any

def extract_national_budget_2026_estimates() -> Dict[str, Any]:
    """
    Returns estimated values for 2026 National Budget based on user research.
    Source: 'Zakon o budžetu 2026' (simulated/researched).
    """
    return {
        "revenues": [
            {"label": "VAT", "amount": 900_000_000_000},  # Example placeholder based on ~8-9bn EUR
            {"label": "Excise", "amount": 400_000_000_000},
            {"label": "Customs", "amount": 90_000_000_000},
            {"label": "Corporate Income Tax", "amount": 250_000_000_000},
            {"label": "Personal Income Tax (National Share)", "amount": 150_000_000_000},
            {"label": "Non-tax Revenue", "amount": 180_000_000_000},
        ],
        "spending": [
            {"label": "Wages", "amount": 500_000_000_000},
            {"label": "Goods & Services", "amount": 200_000_000_000},
            {"label": "Subsidies", "amount": 150_000_000_000},
            {"label": "Capital Investment", "amount": 600_000_000_000}, # Including Expo 2027
            {"label": "Interest Payments", "amount": 180_000_000_000},
        ],
        "transfers_to_local": 60_000_000_000, # Approximate
        "transfers_to_funds": 250_000_000_000, # PIO/RFZO support
    }

def extract_local_aggregates_2023() -> Dict[str, Any]:
    """
    Returns aggregate local government data (approx 2023/2024 execution).
    Source: Fiscal Council Reports.
    """
    return {
        "revenues": [
            {"label": "Property Tax", "amount": 45_000_000_000}, # ~400m EUR
            {"label": "Wage Tax Share (Local)", "amount": 200_000_000_000},
            {"label": "Local Communal Fees", "amount": 30_000_000_000},
        ],
        "spending": [
            {"label": "Wages (Local)", "amount": 120_000_000_000},
            {"label": "Goods & Services (Local)", "amount": 100_000_000_000},
            {"label": "Subsidies (Transport etc)", "amount": 40_000_000_000},
            {"label": "Capital Investment (Local)", "amount": 80_000_000_000},
        ],
        "transfers_from_national": 60_000_000_000,
    }

def extract_social_funds_2024() -> Dict[str, Any]:
    """
    Returns PIO (Pension) and RFZO (Health) fund plans.
    """
    return {
        "PIO": {
            "revenues": [{"label": "Pension Contributions", "amount": 800_000_000_000}],
            "spending": [{"label": "Pensions", "amount": 1_000_000_000_000}], # Deficit covered by budget
            "transfers_from_budget": 200_000_000_000
        },
        "RFZO": {
            "revenues": [{"label": "Health Contributions", "amount": 400_000_000_000}],
            "spending": [{"label": "Healthcare Services", "amount": 450_000_000_000}],
            "transfers_from_budget": 50_000_000_000
        }
    }
