"""
np.nan_to_num(array , nan=value) -> default value = 0
"""

import numpy as np

arr = np.array([1,2,np.nan , 4 ])

cleaned_arr = np.nan_to_num(arr)

print(cleaned_arr)
