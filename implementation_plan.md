# Implementation Plan - Serbian Fiscal Policy Simulator

## Goal Description
Create a Python-based interactive application using **Streamlit** that allows users to simulate fiscal policies in Serbia.

**Core Objectives:**
1.  **Macro Impact:** Visualized on National Budget + **Aggregate Local Budget**.
2.  **Micro Impact:** Visualized on **Local Profiles** (City/Town/Rural) + **Individual Person Profiles**.

The policies will be simulated on either of two distinct datasets.

**Datasets:**
1.  **Dataset A (Latest Reliable):** A "Composite Snapshot" derived from the most recent valid data source for each category (range 2023-2026).
2.  **Dataset B (2027 Estimate):** A projection for 2027, based on extrapolating trends from the previous few years and publicly available projections.

## User Review Required
> [!IMPORTANT]
> **Data Strategy - The ETL Pipeline:**
> We will create a dedicated `data/etl` module:
> 1.  **Extract:** Raw inputs (2026 Budget Figures, Fiscal Council Local Estimates).
> 2.  **Transform:** Merge National + Local into `ConsolidatedBudget` object. Calculate missing lines (e.g. Property Tax) using 2024/2025 execution ratios.
> 3.  **Load:** Save as `latest_reliable.json`.
>
> **TDD Mandate:** Tests will be written *before* implementation code. All verification is automated.

## Proposed Requirements

### 1. Interactive Parameters ("The Fiddles")
*   **Revenue:** Fine-tuned rates (VAT, PIT with brackets, Contributions, CIT, Property, Capital Gains).
*   **Splits:** Configurable % of each tax going to National vs. Local.
*   **Transfers:** Explicit "Central Gov Transfers to Local Level" slider (Global Amount or Formula-based for poor vs rich locales).
*   **Expenditure:** Allocations for specific sectors (Health, Ed, etc.) with National/Local split capability.

### 2. Data Composition Strategy (The "Hard" Part)
We will build `latest_reliable.json` by merging:
*   **National Tax Revenue:** Latest Budget Execution Report (e.g. 2024/25).
*   **Contributions:** Latest PIO/RFZO Financial Plans.
*   **Local Tax:** Fiscal Council "Local Public Finance" Aggregates (Latest available, e.g. 2023).
*   **Cross-Check:** If *Total Property Tax* in Fiscal Council Report != *Budget Execution* proxy, we prioritize the Fiscal Council (Subject Matter Expert).

### 3. Architecture

**Tech Stack:** Python 3.12+, Streamlit, Plotly (No Pandas for core logic).

**File Structure:**
```text
/
├── data/
│   ├── etl/
│   │   ├── extractors.py     # Pulls data from specific sources (Budget Law, Reports) and parses raw numbers
│   │   ├── composer.py       # The "Composite" Logic: Picks latest valid year per item
│   │   ├── projector.py      # The projection logic for 2027 based on extrapolation from previous years and publicly available projections
│   │   ├── transformers.py   # Combines and calculates data
│   │   ├── validator.py      # Automated Integrity Checks
│   │   └── loader.py         # Saves JSON
│   ├── schemas.py            # Pydantic: The strict shape of the Budget object
│   ├── main.py               # Has functions for creating both datasets: latest_reliable (extract, compose, transform, validate, load), and projection_2027 (extract, project, transform, validate, load)
│   └── snapshots/
│       ├── latest_reliable.json
│       └── projection_2027.json
├── engine/
│   ├── __init__.py
│   ├── types.py              # Dataclasses (Inputs/Outputs)
│   ├── macro_model.py        # Logic: National + Agg Local + Transfers
│   ├── micro_model_local.py  # Logic: City vs Town vs Rural Profile
│   ├── micro_model_person.py # Logic: High income vs Low income vs Unemployed vs Pensioner vs Family with children
│   └── scenario_manager.py   # Logic: Loads 'Mode', applies 'Fiddles'
├── ui/
│   ├── dashboard.py          # Main Layout
│   ├── sidebar.py            # Policy Inputs (inc. Transfers)
│   └── views/
│       ├── macro_view.py     # National + Aggregate Local Tables
│       ├── local_view.py     # Profile Comparisons
│       └── person_view.py    # Individual comparisons
├── tests/
│   ├── test_data_integrity.py # Checks JSON files against Schema
│   └── test_fiscal_logic.py  # TDD Contracts covering all public methods in engine and what is possible to cover in ui
├── app.py
└── requirements.txt
```

## Verification Plan
1.  **Data:** `pytest tests/test_data_integrity.py` (Passes if `latest_reliable.json` is balanced).
2.  **Logic:** `pytest tests/test_fiscal_logic.py`.
