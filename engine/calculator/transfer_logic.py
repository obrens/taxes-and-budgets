from typing import Dict
from engine.types import LocalProfile

def calculate_local_transfer(profile: LocalProfile, weights: Dict[str, float]) -> float:
    """
    Calculates a raw 'Need Score' for a municipality.
    In a real full-system simulation, we would normalize this score against the sum of ALL scores 
    to determine the % of the total pool.
    
    For this 'Micro Logic' test, we return the raw weighted score to prove that 
    High Deprivation -> Higher Score.
    """
    # Normalize inputs broadly for the score roughly 0-1 range
    # Population factor: heavily discounted log scale or per-capita logic usually, 
    # but here we simplify: straight weights on normalized features.
    
    # Since we are comparing relative, we assume inputs are somehow scale-comparable 
    # OR we just apply weights to the raw attributes (which is messy but works for 'More is More').
    
    # Better approach for 'Equalization':
    # Score = (Pop * W_pop) * (Deprivation_Factor * W_dep) 
    # Deprivation Index 1.0 (Poor) should BOOST the transfer.
    # Deprivation Index 0.0 (Rich) should REDUCE it? Or just get baseline?
    
    # Let's say: 
    # Base Share = Population
    # Multiplier = 1 + (Deprivation * W_dep)
    
    # WAIT, strict user requirement: "Formula-based for poor vs rich locales"
    
    # Let's assume the score is per-capita intensity.
    # Score = (Deprivation_Index * W_dep) + (Area_Factor * W_area)
    # Area Factor hard to normalize without global context.
    
    # Let's stick to the test expectation: 
    # rural_share > city_share
    # where Rural has High Deprivation.
    
    score = (profile.deprivation_index * weights["deprivation"]) 
    
    # Normalize Population (e.g. per 100k chunks) to make it comparable to 0-1 Index
    # otherwise 10,000 pop * 0.1 weight >> 1.0 dep * 0.9 weight
    pop_score = (profile.population / 100_000.0)
    
    score += (pop_score * weights["population"])
    score += (profile.area_km2 * weights["area"])
    
    return score
