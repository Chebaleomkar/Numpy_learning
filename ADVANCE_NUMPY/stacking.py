""" 
- verticlaly
- horizontally

vstack() => row Wise
hstack()  => col wise
"""

import numpy as np

arr1 = np.array([1,2,3 , 7 , 8 ,9])
arr2 = np.array([4,5,6, 7 ,8 ,9])

# vertical stacking
print(np.vstack((arr1,arr2)))

# horizontal stacking
print(np.hstack((arr1,arr2)))