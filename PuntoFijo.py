import sympy as sp

def fPoint(y, error):
    x = sp.Symbol('x')
    exp = sp.sympify(y)
    plt1 = sp.plot(exp,  xlim=[-25,25], ylim=[-50,50])
    xo = int(input("Seleccione la X incicial: "))
    inv = input("Ingresa la función correspondiente a x=g(X): ")
    gx = sp.sympify(inv)
    xi = xo 
    counter = 0
    iterations = 0
    er = 0.001
    
    while True:  
        if counter >= 5 or iterations > 100:
            new = input(f"El error no disminuye desde el punto inicial {xo} después de 5 iteraciones o ya fueron demasiadas. Seleccione otra g(x): ")
            gx = sp.sympify(new)
            counter = 0
            iterations = 0
            xi = xo

        gxi = gx.evalf(subs={x:xi})
        
        err = sp.Abs((gxi-xi)/gxi)

        if er != 0.001 and err >= er:
            counter += 1

        if err <= error:
            print(f"El resultado es: {gxi}")
            break

        xi = gxi
        iterations += 1


def main():
    y = input("Ingresa la funcion a evaluar: ")
    error = float(input("¿Que porcentaje de error encuentras aceptable? ")) / 100
    fPoint(y, error)

main()