import os
import json
from enum import Enum
from typing import Dict, List, Optional
from data.schemas import ConsolidatedBudget
from engine.types import FiscalPolicy, LocalProfile, PersonProfile
from engine.macro_model import MacroFiscalModel
from engine.micro_model_local import calculate_local_budget_impact, LocalBudgetResult
from engine.micro_model_person import calculate_person_net_income

SNAPSHOT_DIR = "data/snapshots"

class SimulationMode(Enum):
    RELIABLE = "latest_reliable.json"
    VISION_2027 = "projection_2027.json"

class ScenarioManager:
    def __init__(self):
        self._cache: Dict[str, ConsolidatedBudget] = {}
        self.load_snapshots()
        
    def load_snapshots(self):
        """Loads available JSON data into memory."""
        for mode in SimulationMode:
            path = os.path.join(SNAPSHOT_DIR, mode.value)
            if os.path.exists(path):
                with open(path, 'r') as f:
                    data = json.load(f)
                    self._cache[mode.name] = ConsolidatedBudget(**data)
            else:
                print(f"[Warning] Snapshot not found: {path}")

    def get_baseline(self, mode_name: str) -> ConsolidatedBudget:
        return self._cache.get(mode_name)

    def run_macro_simulation(self, mode_name: str, policy: FiscalPolicy) -> ConsolidatedBudget:
        base = self._cache.get(mode_name)
        if not base:
             raise ValueError(f"Dataset {mode_name} not loaded.")
        
        model = MacroFiscalModel(base)
        return model.run_simulation(policy)

    def run_micro_local_simulation(self, profiles: List[LocalProfile], policy: FiscalPolicy) -> Dict[str, LocalBudgetResult]:
        results = {}
        for p in profiles:
            results[p.name] = calculate_local_budget_impact(p, policy)
        return results

    def run_micro_person_simulation(self, profiles: List[PersonProfile], policy: FiscalPolicy) -> Dict[str, float]:
        """Returns Net Income for each person profile."""
        results = {}
        for p in profiles:
            results[p.name] = calculate_person_net_income(p, policy)
        return results
