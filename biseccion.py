import sympy as sp

def bisect(y, error):
    x = sp.Symbol('x')
    exp = sp.sympify(y)
    xl = None 
    xu = None
    for i in range(-50, 50):
        a = exp.evalf(subs={x: i})
        b = exp.evalf(subs={x: i + 1})
        if a*b < 0:
            xl = i
            xu = i + 1
            break
    print(f"xl = {xl}, xu = {xu}")
    
    if xl is None or xu is None:
        print("No se encontró un intervalo con cambio de signo :[")
        return None
    
    xr_prev = 0  
    for i in range(100):  
        xr = (xl + xu)/2 
        fxl = exp.evalf(subs={x:xl})
        fxr = exp.evalf(subs={x:xr})
        
        if xr != 0:
            err = abs((xr-xr_prev)/xr)
        else:
            err = 0 
        
        if err <= error:
            print(f"La raíz encontrada es: {xr:.6f}")
            return xr
        if fxl*fxr < 0:
            xu = xr  
        else:
            xl = xr  
        xr_prev = xr 
        print(f"iteracion {i}: xr = {xr}")

    print("No se alcanzó el error deseado después de 100 iteraciones.")
    return xr

def main():
    y = "x**5 + x**4 - 5*x**3 + 3*x**2"
    error = float(input("¿Que porcentaje de error encuentras aceptable? ")) / 100
    bisect(y, error)

main()