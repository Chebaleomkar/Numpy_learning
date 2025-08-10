import numpy as np

arr_2d = np.array([[1,2,3] , [10,20,30]])

# insert new row at index 1

new_arr_2d = np.insert(arr_2d , 0 , [5,10,15] , axis=None)

print(new_arr_2d)