python_list = [1,23 , 4,5]
# print(python_list)

import numpy as np 
np_array = np.array([1,23,4,5,6])
# print(np_array)

arr_2d = np.array([[1,2,3] , [4,5,6]])
# print(arr_2d)


multi_dimension = np.array([[2,4,6 ] , 
                            [8,10,12]])

# print(multi_dimension)

####  DEFAULT VALUES

## ZEROS

zeros_arr = np.zeros((5,5))
# print(zeros_arr)

###  ONES

ones_array  = np.ones((2,3))
# print(ones_array)

# FULL FUNCTION

filled_arr = np.full((2,6) , 7)

print(filled_arr)


#### CREATING SEQUENCES OF NUMBERS IN NUMPY

arr = np.arange(1,10,2) # arange(start , stop , step)
# print(arr)

arr2 = np.arange(5,50,50)
# print(arr2)

####    CREATEING IDENTITTY MATRICES

identity_matrix  =  np. eye(4)  # eye(size)
print(identity_matrix)

