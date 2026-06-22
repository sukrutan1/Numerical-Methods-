import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# ============================================================
# DATA
# ============================================================
x_points = [2000, 2002, 2004, 2006, 2008, 2010, 2012, 2014, 2016, 2018]
y_points = [245000, 258000, 271000, 289000, 310000, 334000, 359000, 381000, 402000, 428000]

# Symbolic variable
x = sp.Symbol('x')

# ============================================================
# CONSTRUCT THE LAGRANGE INTERPOLATION POLYNOMIAL
# ============================================================
P = 0
n = len(x_points)

for i in range(n):
    L_i = 1
    for j in range(n):
        if i != j:
            L_i *= (x - x_points[j]) / (x_points[i] - x_points[j])
    P += y_points[i] * L_i

# Question 1a: Construct the Lagrange interpolation polynomial
print("Lagrange Interpolation Polynomial P(x):")
print("---------------------------------------")
# Using sp.N to round coefficients nicely, as they can get very long
print(str(sp.N(sp.expand(P), 6)))
print("\n")

# ============================================================
# ESTIMATE POPULATION IN YEAR 2009
# ============================================================
# Question 1b: Estimate the population of the city in the year 2009.
x_value = 2009
estimated_population = P.subs(x, x_value)

print("Estimated population in the year 2009:")
print("---------------------------------------")
print(f"P({x_value}) = {round(float(estimated_population), 2)}")
print("\n")

# ============================================================
# CONVERT SYMBOLIC FUNCTION TO NUMERICAL FUNCTION
# ============================================================
f = sp.lambdify(x, P, 'numpy')

# Generate graph points
x_graph = np.linspace(min(x_points), max(x_points), 400)
y_graph = f(x_graph)

# ============================================================
# PLOT GRAPH
# ============================================================
# Question 1c: Plot the interpolation polynomial and the given population data on the same graph.
plt.figure(figsize=(9, 5))

# Polynomial curve
plt.plot(x_graph, y_graph, label="Lagrange Interpolation Polynomial", color="blue")

# Original data points
plt.scatter(x_points, y_points, label="Given Population Data", color="red", zorder=5)

# Estimated point
plt.scatter(x_value, estimated_population, label=f"Estimated Population ({x_value})", color="green", zorder=5)

plt.xlabel("Year")
plt.ylabel("Population")
plt.title("Population Estimation Using Lagrange Interpolation")
plt.legend()
plt.grid(True)
plt.savefig("Q1_plot.png", dpi=300, bbox_inches='tight')
print("Graph successfully saved as Q1_plot.png")
plt.show()
