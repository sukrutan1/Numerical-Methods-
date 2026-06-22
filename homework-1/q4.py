import numpy as np

def doolittle_decomposition(A):
    n = A.shape[0]
    L = np.eye(n)
    U = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(i, n):
            s = sum(L[i, k] * U[k, j] for k in range(i))
            U[i, j] = A[i, j] - s
        for j in range(i + 1, n):
            s = sum(L[j, k] * U[k, i] for k in range(i))
            L[j, i] = (A[j, i] - s) / U[i, i]
    return L, U

def forward_substitution(L, b):
    n = len(b)
    y = np.zeros(n, dtype=float)
    for i in range(n):
        s = sum(L[i, j] * y[j] for j in range(i))
        y[i] = (b[i] - s) / L[i, i]
    return y

def backward_substitution(U, y):
    n = len(y)
    x = np.zeros(n, dtype=float)
    for i in range(n - 1, -1, -1):
        s = sum(U[i, j] * x[j] for j in range(i + 1, n))
        x[i] = (y[i] - s) / U[i, i]
    return x

if __name__ == "__main__":
    print("=" * 60)
    print("Question 4: LU Decomposition")
    print("=" * 60)
    A_lu = np.array([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]], dtype=float)
    b_lu = np.array([8, -11, -3], dtype=float)
    L, U = doolittle_decomposition(A_lu)
    y_lu = forward_substitution(L, b_lu)
    x_lu = backward_substitution(U, y_lu)
    
    print(f"A = \n{A_lu}\n")
    print(f"b = {b_lu}\n")
    print(f"L = \n{L}\n")
    print(f"U = \n{U}\n")
    print(f"Solution x = {x_lu}\n")
    print(f"Verification Ax = {A_lu @ x_lu}")
