import numpy as np

arr  = np.array([11,12,13,14,15,20,25,50])

print(arr[1:5])  # return 5 elements from start = index1 to end - indext5
print(arr[:2])   # starting to index2-1 = 1 means index 0 and index 1 will return
print(arr[::3])  # start to end but with step 3. Every 3rd element will be accessed
print(arr[::-2]) # end to start with step -2 . Every 2nd element will be accessed from last to start

arr_postive = np.arange(5 , 50 , 10)
print(arr_postive)

arr_negative = np.arange(50 , 5 , -5)
print(arr_negative)