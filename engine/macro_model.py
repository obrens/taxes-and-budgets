from engine.types import FiscalPolicy
from data.schemas import ConsolidatedBudget
from data.etl.transformers import transform_consolidate
import copy

class MacroFiscalModel:
    def __init__(self, base_budget: ConsolidatedBudget):
        self.base_budget = base_budget
        
    def run_simulation(self, policy: FiscalPolicy) -> ConsolidatedBudget:
        # Create a deep copy to avoid mutating the snapshot
        sim_budget = copy.deepcopy(self.base_budget)
        
        # 1. Apply Transfer Policy
        # Overwrite the 'Transfers' lines
        sim_budget.national.transfers_to_local_level = policy.transfer_pool_total
        sim_budget.local_aggregate.transfers_from_national = policy.transfer_pool_total
        
        # 2. Apply VAT Policy
        # Assuming base data was collected at 20%
        # New Revenue = Old Revenue * (New Rate / 0.20)
        # Note: In a real model we'd check elasticity, but here linear scaling.
        vat_scale = policy.vat_standard_rate / 0.20
        
        for r in sim_budget.national.revenues:
            if "VAT" in r.label:
                r.amount *= vat_scale
                
        # 3. Apply Wage Tax Split Policy
        # First, recover the "Total Wage Tax Collected" from the base data splits.
        # We need to find the lines in National and Local.
        
        nat_wage_rev_item = next((r for r in sim_budget.national.revenues if "Personal Income Tax" in r.label), None)
        loc_wage_rev_item = next((r for r in sim_budget.local_aggregate.revenues if "Wage Tax Share" in r.label), None)
        
        if nat_wage_rev_item and loc_wage_rev_item:
            # Reconstruct Total Pool
            # Note: This pool might include capital gains/annual tax in the "Personal Income Tax" line 
            # if the extractor wasn't granular, but for the purpose of this simulation 
            # we assume these specific lines represent the shared wage tax.
            
            total_wage_tax = nat_wage_rev_item.amount + loc_wage_rev_item.amount
            
            # Apply new split
            new_local_amount = total_wage_tax * policy.wage_tax_share_local
            new_national_amount = total_wage_tax * (1.0 - policy.wage_tax_share_local)
            
            # Update Simulated Budget
            nat_wage_rev_item.amount = new_national_amount
            loc_wage_rev_item.amount = new_local_amount
            
        # 4. Re-calculate Section Totals (Critical: Update cached sums)
        # National
        sim_budget.national.total_revenue = sum(r.amount for r in sim_budget.national.revenues)
        sim_budget.national.total_spending = (
            sum(s.amount for s in sim_budget.national.spending) + 
            sim_budget.national.transfers_to_local_level + 
            sim_budget.national.transfers_to_social_funds
        )
        
        # Local
        sim_budget.local_aggregate.total_revenue = (
            sum(r.amount for r in sim_budget.local_aggregate.revenues) + 
            sim_budget.local_aggregate.transfers_from_national
        )
        sim_budget.local_aggregate.total_spending = sum(s.amount for s in sim_budget.local_aggregate.spending)

        # 5. Re-calculate Aggregates (Revenue, Spending, Deficits)
        transform_consolidate(sim_budget)
        
        return sim_budget
