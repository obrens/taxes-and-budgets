from ..schemas import ConsolidatedBudget
import json
import os

SNAPSHOT_DIR = "data/snapshots"

def save_snapshot(budget: ConsolidatedBudget, filename: str):
    """
    Saves the budget object to data/snapshots/{filename}.
    """
    filepath = os.path.join(SNAPSHOT_DIR, filename)
    with open(filepath, "w") as f:
        f.write(budget.model_dump_json(indent=2))
        
    print(f"Saved snapshot to {filepath}")
