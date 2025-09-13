import numpy as np

def gauss_siedel(a, b, n, err, x1 = 0, x2 = 0, x3 = 0):
    e1 = 1.0
    e2 = 1.0
    e3 = 1.0
    i = 1
    prev1 = x1
    prev2 = x2
    prev3 = x3
    while e1 >= err or e2 >= err or e3 >= err:
        
        x1 = (b[0][0] - a[0][1]*x2 - a[0][2]*x3) / a[0][0]
        x2 = (b[1][0] - a[1][0]*x1 - a[1][2]*x3) / a[1][1]
        x3 = (b[2][0] - a[2][0]*x1 - a[2][1]*x2) / a[2][2]

        # calcular errores 
        e1 = (np.abs(x1 - prev1) / np.abs(x1)) 
        e2 = (np.abs(x2 - prev2) / np.abs(x2)) 
        e3 = (np.abs(x3 - prev3) / np.abs(x3))

        prev1 = x1
        prev2 = x2
        prev3 = x3

        print(f"Paso {i}:\n x1 = [{x1},{e1}]\n x2 = [{x2},{e2}]\n x3 = [{x3},{e3}]\n")
        i += 1

    # Imprimir
    print(f"x1 = {x1:.4f}")
    print(f"x2 = {x2:.4f}")
    print(f"x3 = {x3:.4f}")

    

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
    gauss_siedel(a, b, elementos, 0.001)

main()