# ENMF514_Group4_FinalProject
# Production Optimizer (ENMF 514 – Group 4 Final Project)

A web app that finds the weekly production plan that maximizes total contribution margin, given limited machine hours and a limited material budget. It uses mixed-integer linear programming (MILP) through SciPy's `milp` solver, with a Streamlit interface.

## Features

- Enter the number of products (1–26) and the weekly machine hours and material budget
- Edit a table of per-product data: margin, machine time, material cost, and minimum and maximum production
- Solves for the whole-number production quantities that maximize total margin
- Shows the maximum weekly margin, resource usage against limits, units per product, and a bar chart
- Runs a built-in check that the result satisfies every constraint

## Project Structure

| File | Purpose |
|---|---|
| `Core.py` | Solver module: contains `solve()`, which builds and solves the MILP |
| `App.py` | Streamlit interface: collects inputs, calls `solve()`, displays results |
| `requirements.txt` | Python dependencies |

## Installation

```bash
git clone https://github.com/ashercoolguy123/ENMF514_Group4_FinalProject.git
cd ENMF514_Group4_FinalProject
pip install -r requirements.txt
```

## Usage

```bash
streamlit run App.py
```

1. Set the number of products, machine hours per week, and material budget.
2. Edit the product table (example values are pre-filled).
3. Click **Find Optimal Production**.

## Model

For products *i* = 1…n, with units produced *x_i*:

- **Maximize** Σ margin_i · x_i
- **Subject to**
  - Σ machine_time_i · x_i ≤ machine hours available
  - Σ material_cost_i · x_i ≤ material budget
  - minimum_i ≤ x_i ≤ maximum_i, with x_i integer

## Inputs

| Input | Description |
|---|---|
| Margin | Contribution margin per unit ($) |
| Machine_Time | Machine hours needed per unit |
| Material_Cost | Material cost per unit ($) |
| Minimum / Maximum | Lowest and highest weekly production quantity |
| Machine hours per week | Total machine time available |
| Material budget | Total weekly spending on materials ($) |

## Notes and Limitations

- If the minimum quantities alone exceed the machine hours or budget, no feasible plan exists and the app shows an error.
- Margins, times, and costs are assumed constant per unit, and all inputs are deterministic.
- The plan covers a single week with no inventory carried over.

## Authors

ENMF 514, Group 4: Asher Cuming, Milan Ponjevic, Joey Plenzik
