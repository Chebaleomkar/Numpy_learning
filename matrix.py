import numpy as np

matrix1 = np.array([[1,2,3] , [4,5,6]])

print(matrix1)

# access element
print(matrix1[0,2])

# Addition
a = np.array([[4,4] , [5,5]])
b = np.array([[5,6] , [7,9]])
add = a+b
print("Addition of Matrix ", add)
sub = a-b
print("Subtraction of Matrix " , sub )

Scaler_mul = 2*a
print("Multiplication of scalar  Matrix " , Scaler_mul)

matrix_mul = np.dot(a,b)
print("Matrix multiplication " , matrix_mul)

transpose = a.T
print("Transpose " , transpose)

# matrix-vector multiplication

v = np.array([1,2]) # 2D vector
result  = a@v
print("Matrix-Vector Multiplication ", result)

# Q

C = np.array([[2,1] , [0,3]])
D = np.array([[4,5] , [6,7]])
DotCD = np.dot(C ,D)
print(DotCD)
