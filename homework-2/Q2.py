import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import pandas as pd

# ------------------------------------------------------------
# Given data
# ------------------------------------------------------------
x = np.array([2000, 2002, 2004, 2006, 2008, 2010, 2012, 2014, 2016, 2018], dtype=float)
y = np.array([245000, 258000, 271000, 289000, 310000, 334000, 359000, 381000, 402000, 428000], dtype=float)

# ------------------------------------------------------------
# Newton divided difference table
# ------------------------------------------------------------
def divided_difference_table(x, y):
    n = len(x)
    table = np.zeros((n, n))
    table[:, 0] = y
    
    for j in range(1, n):
        for i in range(n - j):
            table[i, j] = (table[i + 1, j - 1] - table[i, j - 1]) / (x[i + j] - x[i])
            
    return table

# ------------------------------------------------------------
# Newton interpolation value
# ------------------------------------------------------------
def newton_interpolation(x, table, value):
    n = len(x)
    result = table[0, 0]
    product_term = 1
    
    for i in range(1, n):
        product_term *= (value - x[i - 1])
        result += table[0, i] * product_term
        
    return result

# ------------------------------------------------------------
# Interpolation polynomial in symbolic form
# ------------------------------------------------------------
def newton_polynomial_form(x, table, variable_name="t"):
    t = sp.Symbol(variable_name)
    n = len(x)
    polynomial = table[0, 0]
    product_term = 1
    
    for i in range(1, n):
        product_term *= (t - x[i - 1])
        polynomial += table[0, i] * product_term
        
    return polynomial

# Question 2a: Construct the divided difference table
table = divided_difference_table(x, y)

print("a) Divided Difference Table:")
print("----------------------------")
# Formatting the table for better display
df_table = pd.DataFrame(table)
# Replacing 0.0 in the upper triangle with empty string for a cleaner view
df_table_clean = df_table.replace(0.0, "")
print(df_table_clean.to_string())
print("\n")

# Question 2b & 2c: Construct and print interpolation polynomial symbolically
t = sp.Symbol("x")
P_newton = newton_polynomial_form(x, table, "x")

print("b, c) Interpolation Polynomial clearly in symbolic form (Newton Form):")
print("----------------------------------------------------------------------")
print(str(sp.N(P_newton, 6)))
print("\n")

print("Interpolation Polynomial clearly in symbolic form (Expanded Form):")
print("------------------------------------------------------------------")
P_expanded = sp.expand(P_newton)
print(str(sp.N(P_expanded, 6)))
print("\n")

# Question 2d: Estimate population in 2009
value = 2009
estimated_population = newton_interpolation(x, table, value)

print(f"d) Estimated population in the year {value}:")
print("--------------------------------------------")
print(f"P({value}) = {estimated_population:.2f}")
print("\n")

# Question 2e: Plot the given data points and interpolation polynomial
x_plot = np.linspace(min(x), max(x), 200)
y_plot = [newton_interpolation(x, table, xi) for xi in x_plot]

plt.figure(figsize=(9, 5))
plt.scatter(x, y, label="Given data points", color="red")
plt.plot(x_plot, y_plot, label="Newton Interpolation Polynomial", color="blue")
plt.scatter(value, estimated_population, label=f"Estimated Point ({value})", color="green", zorder=5)

plt.xlabel("Year")
plt.ylabel("Population")
plt.title("Newton Divided Difference Interpolation")
plt.legend()
plt.grid()
plt.savefig("Q2_plot.png", dpi=300, bbox_inches='tight')
print("Graph successfully saved as Q2_plot.png")
plt.show()
