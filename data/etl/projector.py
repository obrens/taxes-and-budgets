from ..schemas import ConsolidatedBudget
from .composer import compose_latest_reliable
import copy

def project_2027_vision() -> ConsolidatedBudget:
    """
    Creates 'Dataset B' by projecting the reliable dataset forward.
    Assumptions:
    - Real GDP Growth: 4.0%
    - Inflation: 3.0%
    - Nominal Growth: ~7.0%
    """
    base = compose_latest_reliable()
    projection = copy.deepcopy(base)
    
    projection.year = 2027
    projection.dataset_type = "projection"
    
    GROWTH_FACTOR = 1.07
    
    # Project National
    for r in projection.national.revenues:
        r.amount *= GROWTH_FACTOR
    for s in projection.national.spending:
        # Boost Capital Investment for Expo 2027
        if "Capital" in s.label:
            s.amount *= 1.15 
        else:
            s.amount *= GROWTH_FACTOR
            
    projection.national.transfers_to_local_level *= GROWTH_FACTOR
    projection.national.transfers_to_social_funds *= GROWTH_FACTOR
            
    projection.national.total_revenue *= GROWTH_FACTOR
    projection.national.total_spending *= GROWTH_FACTOR
    projection.national.deficit = projection.national.total_revenue - projection.national.total_spending

    # Project Local
    for r in projection.local_aggregate.revenues:
        r.amount *= GROWTH_FACTOR
    for s in projection.local_aggregate.spending:
        s.amount *= GROWTH_FACTOR
    
    projection.local_aggregate.transfers_from_national *= GROWTH_FACTOR
    projection.local_aggregate.total_revenue *= GROWTH_FACTOR 
    projection.local_aggregate.total_spending *= GROWTH_FACTOR
    projection.local_aggregate.deficit = projection.local_aggregate.total_revenue - projection.local_aggregate.total_spending

    # Project Funds
    for f in projection.social_funds:
        for r in f.revenues:
            r.amount *= GROWTH_FACTOR
        for s in f.spending:
            s.amount *= GROWTH_FACTOR # Pensions follow wages roughly
        f.transfers_from_budget *= GROWTH_FACTOR
        f.total_revenue *= GROWTH_FACTOR
        f.total_spending *= GROWTH_FACTOR
        f.deficit = f.total_revenue - f.total_spending

    projection.gdp_estimate *= GROWTH_FACTOR
    # Debt might grow absolute but shrink relative
    projection.public_debt_estimate *= 1.02 

    return projection
