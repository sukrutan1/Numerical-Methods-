import numpy as np
import pandas as pd

def jacobi_method(A, b, x0=None, tol=1e-6, max_iter=500):
    n = len(b)
    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)
    D = np.diag(np.diag(A))
    R = A - D
    D_inv = np.diag(1 / np.diag(A))
    history = []
    for k in range(1, max_iter + 1):
        x_new = D_inv @ (b - R @ x)
        error = np.linalg.norm(x_new - x, ord=np.inf)
        history.append((k, x_new.copy(), error))
        if error < tol:
            return x_new, history
        x = x_new
    return x, history

def gauss_seidel_method(A, b, x0=None, tol=1e-6, max_iter=500):
    n = len(b)
    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)
    history = []
    for k in range(1, max_iter + 1):
        x_old = x.copy()
        for i in range(n):
            sum1 = np.dot(A[i, :i], x[:i])
            sum2 = np.dot(A[i, i+1:], x_old[i+1:])
            x[i] = (b[i] - sum1 - sum2) / A[i, i]
        error = np.linalg.norm(x - x_old, ord=np.inf)
        history.append((k, x.copy(), error))
        if error < tol:
            return x, history
    return x, history

def sor(A, b, x0=None, omega=1.25, tol=1e-6, max_iter=500):
    n = len(b)
    if x0 is None:
        x = np.zeros(n, dtype=float)
    else:
        x = x0.astype(float)
    history = []
    for k in range(1, max_iter + 1):
        x_old = x.copy()
        for i in range(n):
            sigma1 = np.dot(A[i, :i], x[:i])
            sigma2 = np.dot(A[i, i+1:], x_old[i+1:])
            x[i] = (1 - omega) * x_old[i] + (omega / A[i, i]) * (b[i] - sigma1 - sigma2)
        error = np.linalg.norm(x - x_old, ord=np.inf)
        history.append((k, x.copy(), error))
        if error < tol:
            return x, history
    return x, history

if __name__ == "__main__":
    print("=" * 60)
    print("Questions 5, 6, 7: Iterative Methods")
    print("=" * 60)
    A_sys = np.array([
        [2800, 200, 200],
        [400, 900, 0],
        [600, 100, 1500]
    ], dtype=float)
    b_sys = np.array([16e6, 5e6, 8e6], dtype=float)
    
    print("\n--- Diagonal Dominance Check ---")
    print("|2800| > |200| + |200| (2800 > 400)")
    print("|900| > |400| + |0| (900 > 400)")
    print("|1500| > |600| + |100| (1500 > 700)")
    print("The matrix is strictly diagonally dominant, making it highly suitable for iterative methods and guaranteeing convergence.\n")
    
    x0_iter = np.zeros(3)
    tol_iter = 1e-6
    
    print("\n--- Question 5: Jacobi Method ---")
    x_jac, hist_jac = jacobi_method(A_sys, b_sys, x0_iter, tol_iter)
    print(f"Iterations required: {len(hist_jac)}")
    df_jac = pd.DataFrame(hist_jac, columns=['Iteration', 'Approximate Solution', 'Error'])
    print("\nIteration Table:")
    print(df_jac.to_string(index=False))
    print(f"\nFinal Solution: {x_jac}")
    
    print("\n--- Question 6: Gauss-Seidel Method ---")
    x_gs, hist_gs = gauss_seidel_method(A_sys, b_sys, x0_iter, tol_iter)
    print(f"Iterations required: {len(hist_gs)}")
    df_gs = pd.DataFrame(hist_gs, columns=['Iteration', 'Approximate Solution', 'Error'])
    print("\nIteration Table:")
    print(df_gs.to_string(index=False))
    print(f"\nFinal Solution: {x_gs}")
    
    print("\n--- Question 7: SOR Method ---")
    omegas = [0.8, 1.0, 1.2]
    for omega in omegas:
        x_sor, hist_sor = sor(A_sys, b_sys, x0_iter, omega, tol_iter)
        print(f"\n** Omega = {omega} **")
        print(f"Iterations required: {len(hist_sor)}")
        print(f"Solution vector: {x_sor}")
