import numpy as np
import sympy as sp 
import math

    
def main():
    x = sp.Symbol('x') #Symbol convierte una variable en el simbolo de una expresion
    y = x**2 + 1
    #pi1 = sp.plot(y)

    exp = "x**2 + 3*x - 1/2"
    expSymp = sp.sympify(exp)
    n = int(input("Dame un numero: "))
    sums = 0

    for i in range(n):
        expSympD = sp.diff(expSymp, x, i)
        evalCero = expSympD.evalf(6, subs={x:0})
        term = evalCero*(x**i)/math.factorial(i)
        sums += term

    p1 = sp.plot(expSymp, xlim=[-3,2], ylim=[0,7], line_color='blue', show=False) #original
    p2 = sp.plot(sums, xlim=[-3,2], ylim=[0,7], line_color='red', show=False) #mclaurin
    p1.append(p2[0])
    p1.show()

main()