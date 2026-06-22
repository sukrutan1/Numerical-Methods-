import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def f_q1(x):
    return ((1 - x) * (3 + x)**0.5) / (x * (3 + x)**0.5) - 3.06

def df_q1(x):
    u = (1 - x) * (3 + x)**0.5
    v = x * (3 + x)**0.5
    du = -(3 + x)**0.5 + 0.5 * (1 - x) * (3 + x)**(-0.5)
    dv = (3 + x)**0.5 + 0.5 * x * (3 + x)**(-0.5)
    return (du * v - u * dv) / (v**2)

def newton(f, df, x0, tol=1e-6, max_iter=100):
    history = []
    for n in range(1, max_iter + 1):
        fx = f(x0)
        dfx = df(x0)
        if dfx == 0:
            break
        x1 = x0 - fx / dfx
        error = abs(x1 - x0)
        history.append((n, x0, fx, dfx, x1, error))
        if error < tol:
            break
        x0 = x1
    return x1, history

if __name__ == "__main__":
    print("=" * 60)
    print("Question 2: Newton Method")
    print("=" * 60)
    x0 = 0.2
    root_new, hist_new = newton(f_q1, df_q1, x0, tol=1e-6)
    print(f"Initial guess: {x0}")
    print("\nIteration Table:")
    df_new = pd.DataFrame(hist_new, columns=['Iteration', 'x_n', 'f(x_n)', "f'(x_n)", 'x_{n+1}', 'Error'])
    print(df_new.to_string(index=False))
    
    xs = np.linspace(0.1, 0.9, 100)
    ys = [f_q1(x) for x in xs]
    plt.figure()
    plt.plot(xs, ys, label='f(x)')
    plt.axhline(0, color='black', linestyle='--')
    plt.plot(root_new, f_q1(root_new), 'ro', label='Root')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.title('Question 2: Newton Method')
    plt.legend()
    plt.grid(True)
    plt.savefig('q2_plot.png')
    print(f"\nCalculated Root: {root_new}")
    
    print("\nComparison:")
    print("The Newton method converges faster because it requires fewer iterations than the Bisection method to reach the same tolerance level. This is because Newton's method has a quadratic rate of convergence near the root, whereas the Bisection method has a linear rate of convergence.")
