from data.etl.composer import compose_latest_reliable
from data.etl.projector import project_2027_vision
from data.etl.transformers import transform_consolidate
from data.etl.validator import validate_budget_integrity
from data.etl.loader import save_snapshot

def main():
    print("Starting ETL Pipeline...")

    # 1. Dataset A: Latest Reliable
    print("\n[Dataset A] Building 'Latest Reliable'...")
    budget_a = compose_latest_reliable()
    transform_consolidate(budget_a)
    validate_budget_integrity(budget_a)
    save_snapshot(budget_a, "latest_reliable.json")
    print("[Dataset A] Success.")

    # 2. Dataset B: 2027 Vision
    print("\n[Dataset B] Building '2027 Vision'...")
    budget_b = project_2027_vision()
    transform_consolidate(budget_b)
    validate_budget_integrity(budget_b)
    save_snapshot(budget_b, "projection_2027.json")
    print("[Dataset B] Success.")

if __name__ == "__main__":
    main()
