![Numerical Methods Banner](banner.png)

<div align="center">

# Numerical Methods — Python Implementations

**Two complete homework assignments covering classical numerical analysis algorithms,**  
**implemented from scratch in Python with detailed reports and visualizations.**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-1.26-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.8-11557c?style=for-the-badge)](https://matplotlib.org/)
[![SymPy](https://img.shields.io/badge/SymPy-1.12-3B5526?style=for-the-badge)](https://www.sympy.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)

</div>

---

## 📂 Repository Structure

```
numerical-methods/
│
├── 📁 homework-1/              ← Root Finding & Linear Systems
│   ├── 230717014.pdf           — Submitted homework report (PDF)
│   ├── HOMEWORK.pdf            — Original question sheet
│   ├── q1.py                   — Bisection Method
│   ├── q2.py                   — Newton-Raphson Method
│   ├── q3.py                   — Newton for Nonlinear Systems
│   ├── q4.py                   — LU Decomposition (Doolittle)
│   ├── q5_6_7.py               — Jacobi / Gauss-Seidel / SOR
│   ├── Bisection_method.py     — Standalone Bisection implementation
│   ├── *.ipynb                 — Jupyter Notebooks (exploratory)
│   ├── q1_plot.png, q2_plot.png
│   ├── homework_report.md
│   ├── explanations_english.txt
│   └── aciklamalar.txt         (Turkish explanations)
│
└── 📁 homework-2/              ← Interpolation Methods
    ├── NUMERICAL METHODS PYTHON HOMEWORK-2.pdf
    ├── Q1.py                   — Lagrange Interpolation
    ├── Q2.py                   — Newton Divided Difference
    ├── *.ipynb                 — Jupyter Notebooks
    ├── Q1_plot.png, Q2_plot.png
    ├── Homework_Report.txt     (English)
    └── Homework_Report_TR.txt  (Turkish)
```

---

## 📘 Homework 1 — Root Finding & Linear Systems

> **Report:** `homework-1/230717014.pdf`

### Q1 · Bisection Method

The **Bisection Method** is a bracketing root-finding algorithm based on the **Intermediate Value Theorem**. If `f(a)·f(b) < 0`, a root is guaranteed to exist in `[a, b]`. The interval is halved at each step, guaranteeing **linear convergence**.

| Parameter | Value |
|---|---|
| Function | `f(x) = [(1−x)·√(3+x)] / [x·√(3+x)] − 3.06` |
| Initial Interval | `[0.1, 0.9]` |
| Tolerance | `1e-6` |
| Iterations to Converge | **20** |
| **Root Found** | **x ≈ 0.246305** |

```
Convergence: Linear  →  error halves at every step
```

---

### Q2 · Newton-Raphson Method

The **Newton-Raphson Method** uses the tangent line at the current guess to find a better approximation: `x_{n+1} = x_n − f(x_n)/f'(x_n)`. It exhibits **quadratic convergence** near the root.

| Parameter | Value |
|---|---|
| Initial Guess | `x₀ = 0.2` |
| Tolerance | `1e-6` |
| Iterations to Converge | **4** |
| **Root Found** | **x ≈ 0.246305** |

```
Bisection:  20 iterations   (linear convergence)
Newton:      4 iterations   (quadratic convergence)  ← 5× faster
```

> ⚡ Newton-Raphson reached the same root in **80% fewer iterations** than Bisection.

---

### Q3 · Newton's Method for Nonlinear Systems

Extended Newton's method to a **2D nonlinear system** using the **Jacobian matrix**:

```
System:
  x² + y² − 4 = 0   (circle, radius 2)
  eˣ + y − 1 = 0    (exponential curve)

Iteration scheme:  J(xₙ) · Δx = −F(xₙ)  →  x_{n+1} = xₙ + Δx
```

| Parameter | Value |
|---|---|
| Initial Guess | `[x, y] = [1.0, −1.0]` |
| Iterations | **5** |
| **Root Found** | **x ≈ 1.0042, y ≈ −1.7296** |

---

### Q4 · LU Decomposition (Doolittle Algorithm)

Factorizes `A = L·U` where **L** is unit lower-triangular and **U** is upper-triangular. Solves `Ax = b` in two efficient triangular passes.

```python
A = [[ 2,  1, -1],      b = [  8, -11, -3]
     [-3, -1,  2],
     [-2,  1,  2]]

→  Solution:  x = [2.0,  3.0,  −1.0]
→  Verified:  A·x = [8, −11, −3]  ✔
```

**Steps:**  
1. `A = L·U` — Doolittle decomposition  
2. `L·y = b` — Forward substitution  
3. `U·x = y` — Backward substitution  

---

### Q5–Q7 · Iterative Methods — Jacobi / Gauss-Seidel / SOR

**System:** A university budget allocation model (3×3 strictly diagonally dominant matrix)

```
|2800| > |200| + |200|   ✔  (strictly diagonally dominant row 1)
|900|  > |400| + |0|     ✔  (strictly diagonally dominant row 2)
|1500| > |600| + |100|   ✔  (strictly diagonally dominant row 3)
→ Convergence is guaranteed for all iterative methods.
```

**Solution:** `x ≈ [5269.66, 3213.48, 3011.24]`

| Method | Iterations | Convergence Speed |
|---|:---:|---|
| **Jacobi** | 19 | Slowest — uses only old values |
| **Gauss-Seidel** | 9 | 2× faster — uses updated values immediately |
| **SOR (ω = 0.8)** | 17 | Slower — under-relaxation dampens progress |
| **SOR (ω = 1.0)** | 9 | Equivalent to Gauss-Seidel |
| **SOR (ω = 1.2)** | 15 | Over-relaxation overshoots on this system |

> 🏆 **Gauss-Seidel / SOR (ω=1.0)** is optimal for this strictly diagonally dominant system.

---

## 📗 Homework 2 — Interpolation Methods

> **Report:** `homework-2/NUMERICAL METHODS PYTHON HOMEWORK-2.pdf`

**Problem:** Estimate a city's population in **2009** using census data from 2000–2018 (10 data points).

| Year | 2000 | 2002 | 2004 | 2006 | 2008 | 2010 | 2012 | 2014 | 2016 | 2018 |
|---|---|---|---|---|---|---|---|---|---|---|
| Population | 245,000 | 258,000 | 271,000 | 289,000 | 310,000 | 334,000 | 359,000 | 381,000 | 402,000 | 428,000 |

---

### Q1 · Lagrange Interpolation

Constructs a unique degree-9 polynomial that passes through all 10 data points using **Lagrange basis polynomials**:

```
P(x) = Σ yᵢ · Lᵢ(x)      where  Lᵢ(x) = Π (x − xⱼ)/(xᵢ − xⱼ)  for j ≠ i
```

| Result |  |
|---|---|
| Method | Lagrange Interpolation |
| Estimated Population (2009) | **321,655** |

---

### Q2 · Newton Divided Difference

Builds an equivalent polynomial using a **divided difference table**. More efficient when adding new data points later — coefficients are computed incrementally.

```
P(x) = f[x₀] + f[x₀,x₁](x−x₀) + f[x₀,x₁,x₂](x−x₀)(x−x₁) + …
```

| Result |  |
|---|---|
| Method | Newton Divided Difference |
| Estimated Population (2009) | **321,655** |

> ✅ Both methods yield the **exact same result** — confirming the **uniqueness theorem of interpolation polynomials**. The underlying curve is mathematically identical; only the algebraic representation differs.

---

## ⚙️ Setup & Usage

### Requirements

```bash
pip install numpy matplotlib sympy pandas scipy
```

### Run Homework 1

```bash
cd homework-1

python q1.py        # Bisection Method
python q2.py        # Newton-Raphson Method
python q3.py        # Newton for Nonlinear Systems
python q4.py        # LU Decomposition
python q5_6_7.py    # Jacobi / Gauss-Seidel / SOR
```

### Run Homework 2

```bash
cd homework-2

python Q1.py        # Lagrange Interpolation
python Q2.py        # Newton Divided Difference
```

### Launch Jupyter Notebooks

```bash
jupyter notebook
```

---

## 📊 Key Results Summary

| # | Method | Problem | Key Result |
|---|---|---|---|
| 1 | Bisection | Root of f(x) | x ≈ **0.246305** (20 iters) |
| 2 | Newton-Raphson | Root of f(x) | x ≈ **0.246305** (4 iters) |
| 3 | Newton (System) | 2D nonlinear system | **(1.0042, −1.7296)** |
| 4 | LU Decomposition | Ax = b | x = **(2, 3, −1)** |
| 5 | Jacobi | Budget allocation | **(5269.66, 3213.48, 3011.24)** |
| 6 | Gauss-Seidel | Budget allocation | same — in **9 iters** |
| 7 | SOR | Budget allocation | optimal at **ω = 1.0** |
| 8 | Lagrange | Population 2009 | **321,655** |
| 9 | Newton Div. Diff. | Population 2009 | **321,655** |

---

## 📚 Topics Covered

- **Root Finding:** Bisection, Newton-Raphson, convergence comparison
- **Nonlinear Systems:** Multi-variable Newton with Jacobian
- **Direct Methods:** LU Decomposition (Doolittle), forward/backward substitution
- **Iterative Methods:** Jacobi, Gauss-Seidel, SOR — convergence analysis
- **Interpolation:** Lagrange polynomials, Newton Divided Difference tables
- **Visualization:** Matplotlib plots for all methods

---

<div align="center">

*Numerical Methods Course — Python Homework Assignments*

</div>
