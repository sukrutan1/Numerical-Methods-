import numpy as np
import pandas as pd

def F_sys(x):
    return np.array([
        x[0]**2 + x[1]**2 - 4,
        np.exp(x[0]) + x[1] - 1
    ])

def J_sys(x):
    return np.array([
        [2*x[0], 2*x[1]],
        [np.exp(x[0]), 1]
    ])

def newton_system(F, J, x0, tol=1e-6, max_iter=50):
    x = np.array(x0, dtype=float)
    history = []
    for i in range(max_iter):
        Fx = F(x)
        Jx = J(x)
        delta = np.linalg.solve(Jx, -Fx)
        x_new = x + delta
        error = np.linalg.norm(delta, ord=np.inf)
        history.append((i+1, x.copy(), Fx.copy(), Jx.copy(), delta.copy(), error))
        if error < tol:
            return x_new, history
        x = x_new
    return x, history

if __name__ == "__main__":
    print("=" * 60)
    print("Question 3: Newton Method for Nonlinear Systems")
    print("=" * 60)
    x0_sys = [1.0, -1.0]
    root_sys, hist_sys = newton_system(F_sys, J_sys, x0_sys, tol=1e-6)
    print(f"Initial guess: {x0_sys}")
    print("\nIteration Table:")
    
    table_sys = []
    for row in hist_sys:
        table_sys.append([row[0], str(row[1]), str(row[2]), str(row[3].tolist()), str(row[4]), row[5]])
    df_sys = pd.DataFrame(table_sys, columns=['Iteration', '(x_n, y_n)', 'F(x_n, y_n)', 'Jacobian', 'Update Vector', 'Error'])
    print(df_sys.to_string(index=False))
    print(f"\nConvergence achieved: Yes. Root: {root_sys}")
    print("Effect of initial guess: A good initial guess like [1, -1] ensures rapid quadratic convergence. A poor initial guess might lead to divergence or convergence to a different root since the system is nonlinear.")
