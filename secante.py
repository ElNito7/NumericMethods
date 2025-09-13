import sympy as sp

def metodoSecante(fun, error, xi, xj):
    x = sp.Symbol("x")
    y = sp.sympify(fun)

    for i in range(100):
        fx = y.evalf(subs={x:xi})
        xr = xi - (fx*(xi-xj))/(fx-y.evalf(subs={x:xj}))
        err = abs((xr-xi)/xr)
        if err <= error:
            print(f"Lz raíz de la ecuación exta en x = {xr}")
            return xr
        print(f"Iteracion {i}: x = {xr}")
        xj = xi
        xi = xr

    print("No se llegó al resultado después de 100 iteraciones.")
    return None


def main():
    fun = input("Ingresa una funcion: ")
    error = float(input("Ingresa el error aceptado: "))/100
    xi = float(input("Ingresa el valor de xi: "))
    xj = float(input("Ingresa el valor de xi-1: "))
    metodoSecante(fun, error, xi, xj)

main()