import numpy as np
np.set_printoptions(precision=4, suppress=True)

def gauss(a, b, n):
    for i in range(n):
        # Pivoteo 
        maxRow = i
        maxVal = np.abs(a[i][i])
        for j in range(i+1, n):
            if np.abs(a[j][i]) > maxVal:
                maxVal = np.abs(a[j][i])
                maxRow = j
        if maxRow != i:
            a[[i, maxRow]] = a[[maxRow, i]]
            b[[i, maxRow]] = b[[maxRow, i]]


        # Hacia Adelante
        for j in range(i+1, n): 
            factor = a[j][i]/a[i][i]
            a[j] -= a[i]*factor
            b[j] -= b[i]*factor
            
        print(f"Paso {i+1}:\n", np.concatenate((a, b), axis=1))

    # Hacia Atrás
    res = np.zeros(n)
    for i in range(n-1, -1, -1):
        suma = 0
        for j in range(i+1, n):
            suma += a[i][j]*res[j]
        res[i] = (b[i] - suma)/a[i][i]

    # Imprimir
    for i in range(n):
        print(f"x{i+1} = {res[i]:.4f}")
    
    return res

def main():
    n = int(input("¿Cuántos elementos tiene su Matriz A? "))
    elementos = int(np.sqrt(n))
    a = np.zeros((elementos, elementos))
    b = np.zeros((elementos, 1))
    row = 0
    for row in range(elementos):
        for col in range(elementos):
            a[row][col] = float(input(f"Ingresa el elemento ({row+1},{col+1}) de la Matriz A: "))
        b[row] = float(input(f"Ingresa el elemento {row+1} de la Matriz B: "))
    
    print("Matriz:\n", np.concatenate((a, b), axis=1))
    gauss(a, b, elementos)

main()