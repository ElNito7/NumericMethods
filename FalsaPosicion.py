import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import matplotlib.animation as anim

#   Sympy no tiene animaciones por lo que usaremos matplotlib para esa parte del código
#   Metodo qe lleva el calculo por falsa posición
def falsePos(y, error):
    x = sp.Symbol('x')
    exp = sp.sympify(y)

    # aqui se convierte la funcion simbolica de Sympy a una funcion de numpy, que son las que interpreta matplotlib
    f = sp.lambdify(x, exp, "numpy")

    xl = -4
    xu = -3
    fxl = exp.evalf(subs={x:xl})
    fxu = exp.evalf(subs={x:xu})
    # Se busca el valor de xl y xu 
    '''for i in range(-50, 50):
        a = exp.evalf(subs={x: i})
        b = exp.evalf(subs={x: i + 1})
        if a*b < 0:
            xl = i
            xu = i + 1
            fxl = exp.evalf(subs={x:xl})
            fxu = exp.evalf(subs={x:xu})
            break'''
    print(f"xl = {xl}, xu = {xu}")
    # Caso de no encontrar valores 
    if xl is None or xu is None:
        print("No se encontró un intervalo con cambio de signo :[")
        return None
    
    # Empezamos a crear la figura para la animación
    fig, ax = plt.subplots(figsize=(6,4))
    x_vals = np.linspace(-10, 10, 400)
    y_vals = f(x_vals) 
    ax.set_xlim(xl-1, xu+1)
    ax.set_ylim(-5, 5)
    ax.axhline(0, color='black', linewidth=1)

    #Creamos la grafica original de la funcion
    p1, = ax.plot(x_vals, y_vals, 'b', label="Función f(x)")

    #Creamos la linea de falsa posición
    p2, = ax.plot([], [], 'r', label="Línea de falsa posición")

    #Creamos los puntos de Xl, Xu y Xr, con diferentes colores para identificarlos
    xl_point, = ax.plot([], [], 'go', label="xl")
    xu_point, = ax.plot([], [], 'ro', label="xu")
    xr_point, = ax.plot([], [], 'mo', label="xr") 
    xr_text = ax.text(0.05, 0.9, '', transform=ax.transAxes)

    xr_prev = 0  
    iterations = []

    # Se lleva el proceso de falsa posicion
    for i in range(100):  
        fxl = f(xl)
        fxu = f(xu)
        xr = xu - fxu * (xl - xu) / (fxl - fxu)
        fxr = f(xr)

        iterations.append((xl, xu, xr, fxl, fxu, fxr))
        
        if xr != 0:
            err = abs((xr-xr_prev)/xr)
        else:
            err = 0 
        
        if err <= error:
            print(f"La raíz encontrada es: {xr:.6f}")
            break
        elif fxl*fxr < 0:
            xu = xr
        else:
            xl = xr
        xr_prev = xr 
    
    #Funcion para actualizar la grafica
    def update(frame):
        xl, xu, xr, fxl, fxu, fxr = iterations[frame]

        #Se calcula la recta que une fxl y fxu
        union_x = np.array([xl, xu])
        union_y = f(union_x) 

        #Se actualizan los datos de la grafica
        p2.set_data(union_x, union_y)
        xl_point.set_data([xl], [fxl])
        xu_point.set_data([xu], [fxu])
        xr_point.set_data([xr], [fxr])
        
        xr_text.set_text(f'Iteración {frame+1}\nxr = {xr:.6f}')

        return p2, xl_point, xu_point, xr_point, xr_text

    ani = anim.FuncAnimation(fig, update, frames=len(iterations), interval=1000, repeat=True) # Se crea la animación

    ax.legend()
    plt.show() # Mostrar la gráfica animada

def main():
    y = "x**5 +x**4 - 5*x**3 + 3*x**2"
    error = float(input("¿Que porcentaje de error encuentras aceptable? ")) / 100
    falsePos(y, error)

main()