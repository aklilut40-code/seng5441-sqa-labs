# SEng5441 — Black-Box Testing Module (`blackbox/`)

Specification-based (black-box) software testing lab for **SEng5441 (Software Testing and Quality Assurance)** at Mekelle University. Every test case in this folder is derived from input contracts, domain rules, and boundary conditions without inspecting internal implementation details.

## Module Structure

```text
blackbox/
├── README.md
├── age_rules.py
├── form_validation.py
├── registration_rules.py
├── test_age_bva.py
├── test_age_ep.py
├── test_form_validation.py
└── test_registration_rules.py
```

| File | Role | Primary Focus |
| :--- | :--- | :--- |
| `age_rules.py` | System Under Test (SUT) | Age-based eligibility and policy thresholds |
| `test_age_ep.py` | `pytest` suite | Equivalence Partitioning (valid and invalid age classes) |
| `test_age_bva.py` | `pytest` suite | Boundary Value Analysis (on-point and off-point age edges) |
| `form_validation.py` | System Under Test (SUT) | Field and input validation against specification rules |
| `test_form_validation.py` | `pytest` suite | Required fields, format/type checks, and rejection paths |
| `registration_rules.py` | System Under Test (SUT) | Registration eligibility, capacity, and constraint checks |
| `test_registration_rules.py` | `pytest` suite | Positive, negative, and boundary registration scenarios |

## Core Black-Box Techniques Applied

### 1. Equivalence Partitioning (EP)
Groups the input domain into partitions expected to trigger identical behavior (same return value or same exception), reducing redundant test cases while keeping coverage strong:
- **Valid partitions:** Normal in-range values, properly formatted fields, eligible registration states.
- **Invalid partitions:** Out-of-range values, missing or malformed inputs, unsupported types (including booleans masquerading as integers).

### 2. Boundary Value Analysis (BVA)
Targets off-by-one defects where `<` vs. `<=` or `>` vs. `>=` bugs commonly hide:
- **Below boundary:** Adjacent value in the lower/invalid partition.
- **On boundary:** Exact threshold defined by the specification.
- **Above boundary:** Adjacent value in the upper/invalid partition.

### 3. Contract & Exception Separation
Verifies that specification violations fail loudly and predictably (such as `ValueError` for invalid domain ranges and `TypeError` for invalid types) instead of silently returning misleading booleans.

## Running the Tests

From the repository root (`seng5441-sqa-labs/`):

```bash
# Run all black-box tests with verbose output
python3 -m pytest -v blackbox/

# Run individual test suites
python3 -m pytest -v blackbox/test_age_ep.py blackbox/test_age_bva.py
python3 -m pytest -v blackbox/test_form_validation.py
python3 -m pytest -v blackbox/test_registration_rules.py
```

## Mapping to Real STQA Practice

- **Requirements traceability:** Parametrized tests tie directly back to specification rules so policy changes are immediately visible.
- **Regression safety net:** Re-running `pytest` after edits catches unintended side effects without manual re-testing.
- **Defect reporting readiness:** Failing cases supply reproducible inputs, expected vs. actual outcomes, and environment context (Python version, OS, `pytest` output).
- **Repository hygiene:** Local virtual environments and caches (`venv/`, `__pycache__/`, `.pytest_cache/`, `*.pyc`) stay excluded via root `.gitignore`.
