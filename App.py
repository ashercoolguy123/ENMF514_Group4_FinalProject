#Importing the needed libraries 
import numpy as np
import pandas as pd
import scipy
import streamlit as st
from scipy.optimize import milp, LinearConstraint, Bounds
from Core import solve

#create titles

st.title("Production Optimizer")

#set up inputs for users (how many products and constraints)


n = int(st.number_input("Number of products", min_value=1, max_value=26, value=4, step=1))
H = st.number_input("Machine hours per week",  min_value=0.0, value=250.0, step =10.00)
B = st.number_input("Material budget ($)", min_value = 0.0, value=18000.0, step = 200.00)

#Create Table
tab1 = pd.DataFrame({
    "Product": ["A", "B", "C", "D"],
    "Margin": [120,60,90,75],
    "Machine_Time": [2.5,1.0,1.8,1.2],
    "Material_Cost": [80,30,50,45],
    "Minimum": [10,20,15,25],
    "Maximum": [80,150,100,120],
})

#define the table so that it adjusts when n changes
#make empty cells be 0s
#change products to be named alphabetically

def make_table(n):
    table = tab1.reindex(range(n)).fillna(0)
    table["Product"] = [chr(65 + i) for i in range(n)]
    return table

rows=f"editor_{n}"
#show table
prod_info = st.data_editor(make_table(n), key=rows, hide_index=True)

    profit = prod_info["Margin"].to_numpy()
    t = prod_info["Machine_Time"].to_numpy()
    m = prod_info["Material_Cost"].to_numpy()
    minimum = prod_info["Minimum"].to_numpy()
    maximum = prod_info["Maximum"].to_numpy()



if st.button("Find Optimal Production"):
    st.subheader("Results:")
    
    result = solve(profit, t, m, minimum, maximum, H, B)    


    if prod_info.isnull().values.any() or (minimum > maximum).any():
        st.error("Please fill in every cell, and keep each products Minimum below its Maximum.")
        st.stop()
        
    if not result.success:
        st.error("No solution found, there may be to little budget/hours to produce the minimum products required")
        st.stop()
        
    
    #q is the results rounded to be more clean
    q = result.x.round()


    #show the results
    st.metric("Max weekly contribution margin", f"${profit @ q:,.2f}")
    st.metric("Machine hours used", f"{t @ q:,.1f} / {H:,.1f}")
    st.metric("Material budget used", f"${m @ q:,.2f} / ${B:,.2f}")

    #show a results table for how many of each unit was made
    tableout = pd.DataFrame({"Product": prod_info["Product"], "Units": q.astype(int)})

    st.dataframe(tableout, hide_index=True)

    #check to make sure all output values satisfy the constraints
    check = pd.DataFrame({
        "Constraint": ["Machine hours", "Material budget", "Minimum", "Maximum"],
        
        "Satisfied": [t @ q <= H, m @ q <= B, (q >= minimum).all(), (q <= maximum).all()],
    })
    
    st.dataframe(check, hide_index=True)

    st.bar_chart(tableout.set_index("Product"))

