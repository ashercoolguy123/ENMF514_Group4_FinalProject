import scipy
import numpy as np
import pandas as pd
from scipy.optimize import milp, LinearConstraint, Bounds


Default_Vals = pd.DataFrame({
    "Product": ["A", "B", "C", "D"],
    "Margin": [120,60,90,75],
    "Machine_Time": [2.5,1.0,1.8,1.2],
    "Material_Cost": [80,30,50,45],
    "Minimum": [10,20,15,25],
    "Maximum": [80,150,100,120],
})

profit = prod_info["Margin"].to_numpy()
t = prod_info["Machine_Time"].to_numpy()
m = prod_info["Material_Cost"].to_numpy()
minimum = prod_info["Minimum"].to_numpy()
maximum = prod_info["Maximum"].to_numpy()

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
