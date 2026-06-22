import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def f_q1(x):
    return ((1 - x) * (3 + x)**0.5) / (x * (3 + x)**0.5) - 3.06

def bisection(f, a, b, tol=1e-6, max_iter=100):
    history = []
    for n in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        error = abs(b - a) / 2
        history.append((n, a, b, c, fc, error))
        if abs(fc) < tol or error < tol:
            break
        if f(a) * fc < 0:
            b = c
        else:
            a = c
    return c, history

if __name__ == "__main__":
    print("=" * 60)
    print("Question 1: Bisection Method")
    print("=" * 60)
    a, b = 0.1, 0.9
    root_bis, hist_bis = bisection(f_q1, a, b, tol=1e-6)
    print(f"Initial interval: [{a}, {b}]")
    print("\nIteration Table:")
    df_bis = pd.DataFrame(hist_bis, columns=['Iteration', 'a', 'b', 'c', 'f(c)', 'Error'])
    print(df_bis.to_string(index=False))
    
    xs = np.linspace(0.1, 0.9, 100)
    ys = [f_q1(x) for x in xs]
    plt.figure()
    plt.plot(xs, ys, label='f(x)')
    plt.axhline(0, color='black', linestyle='--')
    plt.plot(root_bis, f_q1(root_bis), 'ro', label='Root')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.title('Question 1: Bisection Method')
    plt.legend()
    plt.grid(True)
    plt.savefig('q1_plot.png')
    print(f"\nCalculated Root: {root_bis}")
