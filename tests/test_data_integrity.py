import pytest
import os
import json
from data.schemas import ConsolidatedBudget
from data.etl.validator import validate_budget_integrity

SNAPSHOT_DIR = "data/snapshots"

def load_snapshot(filename):
    path = os.path.join(SNAPSHOT_DIR, filename)
    if not os.path.exists(path):
        pytest.fail(f"Snapshot {filename} does not exist. Run ETL pipeline first.")
    
    with open(path, 'r') as f:
        data = json.load(f)
    return ConsolidatedBudget(**data)

def test_latest_reliable_integrity():
    """
    Verifies 'Dataset A' conforms to schema and math rules.
    """
    budget = load_snapshot("latest_reliable.json")
    assert budget.dataset_type == "reliable"
    assert validate_budget_integrity(budget) == True

def test_projection_2027_integrity():
    """
    Verifies 'Dataset B' conforms to schema and math rules.
    """
    budget = load_snapshot("projection_2027.json")
    assert budget.dataset_type == "projection"
    assert budget.year == 2027
    assert validate_budget_integrity(budget) == True
