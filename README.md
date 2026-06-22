<div align="center">
  <img src="banner.png" alt="Numerical Methods Banner" width="860"/>
</div>

<div align="center">

# Numerical Methods — Python Implementations

**Two complete homework assignments covering classical numerical analysis algorithms,**  
**implemented from scratch in Python with detailed reports and visualizations.**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c?style=for-the-badge)](https://matplotlib.org/)
[![SymPy](https://img.shields.io/badge/SymPy-3B5526?style=for-the-badge)](https://www.sympy.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)

</div>

---

## 📂 Repository Structure

```
numerical-methods/
│
├── 📁 homework-1/                              ← Root Finding & Linear Systems
│   ├── homework-1.pdf                          — Submitted homework report
│   ├── HOMEWORK.pdf                            — Original question sheet
│   ├── q1.py                                   — Bisection Method
│   ├── q2.py                                   — Newton-Raphson Method
│   ├── q3.py                                   — Newton for Nonlinear Systems
│   ├── q4.py                                   — LU Decomposition (Doolittle)
│   ├── q5_6_7.py                               — Jacobi / Gauss-Seidel / SOR
│   ├── Bisection_method.py                     — Standalone Bisection implementation
│   ├── q1_plot.png, q2_plot.png                — Output plots
│   ├── homework_report.md                      — Written report
│   ├── LU_decompositon.ipynb
│   ├── NNewton method and comparisons-1.ipynb
│   ├── Newton_systems.ipynb
│   ├── SOR_method.ipynb
│   ├── jacobi_gaussseidel_iterative method.ipynb
│   └── forward_and_backward_finite_difference.ipynb
│
└── 📁 homework-2/                              ← Interpolation Methods
    ├── homework-2.pdf                          — Submitted homework report
    ├── Q1.py                                   — Lagrange Interpolation
    ├── Q2.py                                   — Newton Divided Difference
    ├── Q1_plot.png, Q2_plot.png                — Output plots
    ├── lagrange_interpolation_temperature.ipynb
    ├── Newton_divided_difference.ipynb
    ├── newton_divided_difference_graph.ipynb
    ├── newton_divided_difference_with_polynomial_executed.ipynb
    └── forward_and_backward_finite_difference.ipynb
```

---

## 📘 Homework 1 — Root Finding & Linear Systems

> **Report:** `homework-1/homework-1.pdf`

### Q1 · Bisection Method

The **Bisection Method** is a bracketing root-finding algorithm based on the **Intermediate Value Theorem**. If `f(a)·f(b) < 0`, a root is guaranteed in `[a, b]`. The interval is halved each step, giving **linear convergence**.

| Parameter | Value |
|---|---|
| Function | `f(x) = [(1−x)·√(3+x)] / [x·√(3+x)] − 3.06` |
| Initial Interval | `[0.1, 0.9]` |
| Tolerance | `1e-6` |
| Iterations | **20** |
| **Root** | **x ≈ 0.246305** |

---

### Q2 · Newton-Raphson Method

Uses the tangent line at each guess: `x_{n+1} = x_n − f(x_n)/f'(x_n)`. Achieves **quadratic convergence** near the root.

| Parameter | Value |
|---|---|
| Initial Guess | `x₀ = 0.2` |
| Tolerance | `1e-6` |
| Iterations | **4** |
| **Root** | **x ≈ 0.246305** |

```
Bisection:   20 iterations   (linear convergence)
Newton:       4 iterations   (quadratic convergence)  ← 5× faster
```

> ⚡ Newton-Raphson reached the same precision in **80% fewer iterations**.

---

### Q3 · Newton's Method for Nonlinear Systems

Extended to a **2D nonlinear system** solved via the **Jacobian matrix**:

```
System:
  x² + y² − 4 = 0   (circle, radius 2)
  eˣ + y − 1 = 0    (exponential curve)

Scheme:  J(xₙ) · Δx = −F(xₙ)  →  x_{n+1} = xₙ + Δx
```

| Parameter | Value |
|---|---|
| Initial Guess | `[1.0, −1.0]` |
| Iterations | **5** |
| **Root** | **x ≈ 1.0042, y ≈ −1.7296** |

---

### Q4 · LU Decomposition (Doolittle Algorithm)

Factorizes `A = L·U` where **L** is unit lower-triangular and **U** is upper-triangular, solving `Ax = b` in two efficient triangular passes.

```
A = [[ 2,  1, -1],      b = [  8, -11, -3]
     [-3, -1,  2],
     [-2,  1,  2]]

→  Solution:   x = [2.0,  3.0,  −1.0]
→  Verified:   A·x = [8, −11, −3]  ✔
```

**Steps:** Decomposition → Forward Substitution (`Ly = b`) → Backward Substitution (`Ux = y`)

---

### Q5–Q7 · Iterative Methods — Jacobi / Gauss-Seidel / SOR

**System:** A university budget allocation model (3×3 strictly diagonally dominant matrix).

```
|2800| > |200| + |200|   ✔
|900|  > |400| + |0|     ✔   → Convergence guaranteed for all iterative methods
|1500| > |600| + |100|   ✔
```

**Solution:** `x ≈ [5269.66, 3213.48, 3011.24]`

| Method | Iterations | Notes |
|---|:---:|---|
| **Jacobi** | 19 | Uses only values from previous iteration |
| **Gauss-Seidel** | 9 | Uses updated values immediately — 2× faster |
| **SOR (ω = 0.8)** | 17 | Under-relaxation — dampens convergence |
| **SOR (ω = 1.0)** | 9 | Equivalent to Gauss-Seidel |
| **SOR (ω = 1.2)** | 15 | Over-relaxation overshoots on this system |

> 🏆 **Gauss-Seidel (= SOR with ω=1.0)** is optimal for this strictly diagonally dominant system.

---

## 📗 Homework 2 — Interpolation Methods

> **Report:** `homework-2/homework-2.pdf`

**Problem:** Estimate a city's population in **2009** from census data spanning 2000–2018.

| Year | 2000 | 2002 | 2004 | 2006 | 2008 | 2010 | 2012 | 2014 | 2016 | 2018 |
|---|---|---|---|---|---|---|---|---|---|---|
| Population | 245,000 | 258,000 | 271,000 | 289,000 | 310,000 | 334,000 | 359,000 | 381,000 | 402,000 | 428,000 |

---

### Q1 · Lagrange Interpolation

Constructs a unique degree-9 polynomial passing through all 10 data points via Lagrange basis polynomials:

```
P(x) = Σ yᵢ · Lᵢ(x)    where   Lᵢ(x) = Π (x − xⱼ)/(xᵢ − xⱼ),  j ≠ i
```

| | |
|---|---|
| Estimated Population (2009) | **321,655** |

---

### Q2 · Newton Divided Difference

Builds an equivalent polynomial using an incremental **divided difference table** — more efficient when new data points are added later.

```
P(x) = f[x₀] + f[x₀,x₁](x−x₀) + f[x₀,x₁,x₂](x−x₀)(x−x₁) + …
```

| | |
|---|---|
| Estimated Population (2009) | **321,655** |

> ✅ Both methods yield **identical results** — confirming the **uniqueness theorem** of interpolation polynomials.

---

## 📊 Key Results Summary

| # | Method | Problem | Result |
|---|---|---|---|
| Q1 | Bisection | Root of f(x) | x ≈ **0.246305** in 20 iters |
| Q2 | Newton-Raphson | Root of f(x) | x ≈ **0.246305** in **4 iters** |
| Q3 | Newton (System) | 2D nonlinear system | **(1.0042, −1.7296)** |
| Q4 | LU Decomposition | Ax = b | x = **(2, 3, −1)** |
| Q5 | Jacobi | Budget allocation | **(5269.66, 3213.48, 3011.24)** in 19 iters |
| Q6 | Gauss-Seidel | Budget allocation | same in **9 iters** |
| Q7 | SOR | Budget allocation | optimal at **ω = 1.0** |
| Q1 | Lagrange | Population 2009 | **321,655** |
| Q2 | Newton Div. Diff. | Population 2009 | **321,655** |

---

## ⚙️ Setup & Usage

### Install dependencies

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

### Open Jupyter Notebooks

```bash
jupyter notebook
```

---

## 📚 Topics Covered

- **Root Finding:** Bisection, Newton-Raphson, convergence comparison
- **Nonlinear Systems:** Multi-variable Newton with Jacobian matrix
- **Direct Methods:** LU Decomposition (Doolittle), forward/backward substitution
- **Iterative Methods:** Jacobi, Gauss-Seidel, SOR — convergence analysis & omega tuning
- **Interpolation:** Lagrange polynomials, Newton Divided Difference tables
- **Visualization:** Matplotlib plots for all methods

---

<div align="center">

*Numerical Methods Course — Python Homework Assignments*

</div>
