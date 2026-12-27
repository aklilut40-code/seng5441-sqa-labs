# SEng5441 — Week 2 Practical Laboratory Guide (`week02_sqa_lab`)

- **Course:** SEng5441 — Software Testing and Quality Assurance
- **Programme:** Software Engineering, Mekelle University
- **Instructor credit in guide:** Zewde T.
- **Source:** `Week_2_Chapter_2_Software_Testing_Lab_Guide.pdf` (Chapter Two: What Is Software Testing?)

## Real STQA Mapping

In real-world STQA, these modules model **input-validation and eligibility gates** inside a course registration workflow:

- **Testing vs. Debugging:** `pytest` executes checks and exposes failures; debugging investigates and fixes the underlying defect.
- **Retesting vs. Regression Testing:** Re-running a targeted case after a fix checks retesting; running the full suite verifies no unintended regressions were introduced.
- **Error → Defect → Failure:** Ambiguous rules or coding mistakes become defects that surface as runtime failures (`False` vs. `True`, `ValueError`, `TypeError`) under specific inputs.
- **Evidence & Risk:** Passing tests support release decisions for the covered conditions, but never prove software is completely defect-free.
- **Lifecycle & Defect Reporting:** Traceable test cases and structured defect reports (ID, title, environment, preconditions, steps, expected/actual results, severity, evidence) support auditability.

## Directory Layout

```text
week02_sqa_lab/
├── README.md
├── registration.py
├── test_registration.py
├── eligibility.py
└── test_eligibility.py
