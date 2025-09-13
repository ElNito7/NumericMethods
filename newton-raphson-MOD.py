import sympy as sp

def newtonRaphson(fun, error):
    x = sp.Symbol('x')
    y = sp.sympify(fun)
    err = 1

    print(sp.factor(y))

    dy = sp.diff(y, x, 1)
    dy2 = sp.diff(y, x, 2)
    print(f"Derivada: {dy}")
    print(f"Segunda derivada: {dy2}")

    sp.plot(y, xlim=[-10, 10], ylim=[-20, 20])

    xo = float(input("Ingresa un valor inicial de x: "))
    xi = xo
    i = 1

    while(err > error):
        fx = y.evalf(subs={x:xi})
        fdy = dy.evalf(subs={x:xi})
        fdy2 = dy2.evalf(subs={x:xi})
        xi = xi - fx*fdy/(fdy**2 - fx*fdy2)
        err = abs((xi-xo)/xi)
        xo = xi
        print(f"Iteración {i}, error: {err}")
        i += 1
    
    print(f"Respuesta: {xi}, error: {err}")
    return xi



def main():
    fun = input("Ingresa una funcion: ")
    error = float(input("Ingresa el error aceptado: "))/100

    newtonRaphson(fun, error)

main()