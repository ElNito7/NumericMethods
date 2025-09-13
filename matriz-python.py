import numpy as np

arr1 = np.array([
    [1, 2, 3, 5, 6, 2],
    [4, 5, 6, 9, 4, 7]
])

arr2 = arr1.flatten()

arr3 = arr2.reshape(2, 2, 3) 

m1 = np.matrix('1 2 3; 4 5 6; 7 8 9') 
m2 = np.matrix('1 2 3; 4 5 6; 7 8 9') 

m3 = m1 * m2
m4 = m1 + m2

'''
    np.diagonal --> te da la diagonal de la matriz
    np.max/min --> te da el valor más grande/pequeño de la matriz
'''
print(arr2)