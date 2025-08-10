
import numpy as np

arr_2d = np.array([[10,20,30] ,[30,40,50]])
print(arr_2d)
print("_________________________")
del_2d = np.delete(arr_2d , 0 , axis=1)  # axis=0 -> delete the row
                                         # axis=1 -> delete the col
print(del_2d)