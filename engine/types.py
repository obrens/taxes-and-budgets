from pydantic import BaseModel, Field
from typing import Dict, Optional

class LocalProfile(BaseModel):
    name: str # e.g. "Big City"
    population: int
    deprivation_index: float = Field(..., ge=0.0, le=1.0) # 0.0 = Rich, 1.0 = Poor
    area_km2: float = 100.0
    
    # Financial Baseline (Real World Data Estimates)
    own_revenue_per_capita: float = 0.0 # From Property Tax etc.
    wage_bill_per_capita: float = 0.0 # For Tax Sharing

class PersonProfile(BaseModel):
    name: str = "Citizen"
    gross_annual_income: float
    num_dependents: int = 0
    is_unemployed: bool = False
    is_pensioner: bool = False

class FiscalPolicy(BaseModel):
    # Tax Rates
    wage_tax_rate: float = 0.10
    wage_tax_non_taxable: float = 28423.0
    
    annual_tax_threshold_1_multiplier: float = 3.0
    annual_tax_rate_1: float = 0.10
    annual_tax_threshold_2_multiplier: float = 6.0
    annual_tax_rate_2: float = 0.15
    
    vat_standard_rate: float = 0.20
    
    # Transfers
    transfer_pool_total: float = 60_000_000_000
    transfer_weight_pop: float = 0.4
    transfer_weight_area: float = 0.1
    transfer_weight_deprivation: float = 0.5
    
    # Tax Sharing
    wage_tax_share_local: float = 0.77
