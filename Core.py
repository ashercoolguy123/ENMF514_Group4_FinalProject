import scipy
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import pandas as pd


def solve(profit, t, m, minimum, maximum, H, B):
    n = len(profit)

    # SciPy doesnt have a maximum function, so instead we just find the minimum of the negative
    Z = -profit

    #create a constraints matrix and an available resources matrix
    Cmat = np.array([t, m])
    Rmat = np.array([H, B])

    #set the constraints limits
    constraints = LinearConstraint(
        Cmat,
        lb=np.array([-np.inf, -np.inf]),
        ub=Rmat
    )

    #set the bounds for the min/max production quantities
    bounds = Bounds(
        lb=minimum,
        ub=maximum)

    #all production variables must be integers
    ints = np.ones(n)

    result = milp(
        c=Z,
        integrality=ints, # says they all need to be integers
        bounds=bounds, # sets the upper and lower bounds for each product
        constraints=constraints, # sets the constraints using the constraints matrix
        options={"time_limit": 30, "mip_rel_gap": 0.0,} #sets the specific running options
    )

    return result


#Making it so core runs on its own
if __name__ == "__main__":
    # default values (Case Study)
    profit  = np.array([120, 60, 90, 75])
    t       = np.array([2.5, 1.0, 1.8, 1.2])
    m       = np.array([80, 30, 50, 45])
    minimum = np.array([10, 20, 15, 25])
    maximum = np.array([80, 150, 100, 120])
    H = 250.0
    B = 18000.0

    result = solve(profit, t, m, minimum, maximum, H, B)

    if not result.success:
        print("No solution found")
    else:
        q = result.x.round().astype(int)
        units = pd.DataFrame({"Product": ["A", "B", "C", "D"], "Units": [q[0],q[1],q[2],q[3]],})
        print(units.to_string(index = False))
        print("Max weekly contribution margin:", profit @ q)
        print("Machine hours used:", t @ q, "/", H)
        print("Material budget used:", m @ q, "/", B)
