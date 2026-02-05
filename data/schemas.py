from pydantic import BaseModel, Field
from typing import Dict, List, Optional

class RevenueItem(BaseModel):
    label: str
    amount: float
    description: Optional[str] = None
    source_doc: Optional[str] = None # Traceability

class SpendingItem(BaseModel):
    label: str
    amount: float
    description: Optional[str] = None
    source_doc: Optional[str] = None

class BudgetSection(BaseModel):
    revenues: List[RevenueItem]
    spending: List[SpendingItem]
    total_revenue: float
    total_spending: float
    deficit: float

class NationalBudget(BudgetSection):
    transfers_to_local_level: float = Field(0.0, description="Total transfers sent to local governments")
    transfers_to_social_funds: float = Field(0.0, description="Transfers to PIO/RFZO to cover deficits")

class LocalBudgetAggregate(BudgetSection):
    transfers_from_national: float = Field(0.0, description="Transfers received from central government")
    share_of_wage_tax: float = Field(0.0, description="Portion of Wage Tax retained by locals")

class SocialFundBudget(BudgetSection):
    fund_name: str  # e.g., PIO, RFZO
    transfers_from_budget: float = Field(0.0, description="Transfers received from national budget")

class ConsolidatedBudget(BaseModel):
    year: int
    dataset_type: str = Field(..., pattern="^(reliable|projection)$")
    national: NationalBudget
    local_aggregate: LocalBudgetAggregate
    social_funds: List[SocialFundBudget]
    
    # Macro Indicators
    total_consolidated_revenue: float
    total_consolidated_spending: float
    consolidated_deficit: float
    gdp_estimate: float
    public_debt_estimate: float
