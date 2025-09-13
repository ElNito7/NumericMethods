import numpy as np

# Set de datos proporcionado por el profesor

# Matriz de Caracteristicas - Variables Predictoras
# intercepto - LOC (miles) - Programadores - Complejidad - Experiencia (años)
X = np.array([
    [1, 13, 3, 4, 3],
    [1, 40, 3, 4, 5],
    [1, 32, 5, 5, 3],
    [1, 28, 2, 7, 4],
    [1, 10, 4, 6, 6],
    [1, 18, 4, 5, 6],
    [1, 37, 4, 4, 4],
    [1, 17, 2, 8, 2],
    [1, 18, 4, 4, 3],
    [1, 26, 4, 5, 5]
])

# Vector de Resultados - Variables Dependientes y - Tiempo (semanas)
y = np.array([16, 29, 30, 28, 15, 16, 28, 27, 20, 25])

# Función para el calculo de los coeficientes por medio de mínimos cuadrados
def calcular_coeficientes(x, y):
    # Calcular la transpuesta de la matriz de características X
    xt = x.T

    # Calcular el producto punto de la matriz transpuesta de X y la matriz original X
    xtx = np.dot(xt, x)

    # Calcular el producto punto de la matriz transpuesta de X y el vector de resultados y
    xty = np.dot(xt, y)

    # Calcular la inversa del producto punto xtx
    xtx_inv = np.linalg.inv(xtx)

    # Retornar los coeficientes con el producto punto de la inversa y xty
    return np.dot(xtx_inv, xty)

# Función que regresa el resultado de la predicción
def predecir(x1, x2, x3, x4, coeficientes):
    # Convertir las variables independientes ingresadas por parametros en un vector, agregando el intercepto
    predictores = np.array([1, x1, x2, x3, x4])

    # Calcular la predicción por medio del producto punto del vector predictores con el vector de los coeficientes
    prediccion = np.dot(predictores, coeficientes)

    # Imprimir el resultado
    print(f"Con un LOC de {x1} mil, {x2} programadores, complejidad de nivel {x3} y experiencia de {x4} años. Se estima que el proyecto se desarrolle en: {prediccion} semanas.")

def main():
    print("<--- Bienvenido --->")
    res = 0
    while res == 0:
        x1 = int(input("Ingresa la cantidad de lineas de código estimadas (LOC) en miles: "))
        x2 = int(input("Ingresa el número de programadores en el equipo: "))
        x3 = int(input("Ingresa el grado de complejidad (1-10): "))
        x4 = int(input("Ingresa la experiencia promedio del equipo (en años): "))

        print("\n<------------------------------------------------------------------------------------->")
        print("<-----------------------------   Calculando Predicción   ----------------------------->")
        print("<------------------------------------------------------------------------------------->")

        predecir(x1, x2, x3, x4, calcular_coeficientes(X, y))

        res = int(input("\n¿Realizar otra predicción? \n [0] --> SI \n [1] --> NO \n"))
    
    print("\n<------------------------------------------------------------------------------------->")
    print("<------------------------------   Cerrando Aplicación   ------------------------------>")
    print("<------------------------------------------------------------------------------------->")

main()