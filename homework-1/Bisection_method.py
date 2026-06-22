#print(1+2)
#print(2**3)
#print(math.sin(math.pi/2))
#print(math.exp(math.log(10)))
#(math.exp(3) *math.sin((3*math.pi)/2)+math.log(math.exp(1)))/2*3-math.tan(0) * (1+math.cos(0)) osman yiğit
#z=complex(2,4)
#print(z)


import math
import numpy as np
def my_bisection(f, a, b, tol): 
    # approximates a root, R, of f bounded 
    # by a and b to within tolerance 
    # | f(m) | < tol with m the midpoint 
    # between a and b Recursive implementation
    
    # check if a and b bound a root
    if np.sign(f(a)) == np.sign(f(b)):
        raise Exception(
         "The scalars a and b do not bound a root")
        
    # get midpoint
    m = (a + b)/2
    
    if np.abs(f(m)) < tol:
        # stopping condition, report m as root
        return m
    elif np.sign(f(a)) == np.sign(f(m)):
        # case where m is an improvement on a. 
        # Make recursive call with a = m
        return my_bisection(f, m, b, tol)
    elif np.sign(f(b)) == np.sign(f(m)):
        # case where m is an improvement on b. 
        # Make recursive call with b = m
        return my_bisection(f, a, m, tol)

# Question 1:
f = lambda x: ((1 - x) * (3 + x)**0.5) / (x * (3 + x)**0.5) - 3.06

# Tolerance is 10^-6
tol = 1e-6
# Initial interval
a = 0.1
b = 0.9

root = my_bisection(f, a, b, tol)
print("\nRoot for Q1 =", root)















