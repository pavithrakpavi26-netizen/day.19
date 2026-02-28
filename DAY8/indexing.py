import numpy as np 
#simple indexing
arr = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print('2nd element on 1st row:',arr[0,1])

# 3D Indexing
arr = np.array([[[1,2,3],[4,5,6,],[7,8,9]]])
print(arr[0,1,2]) # arr [axis,row,column]

# 1D array indexing
arr = np.array([1,2,3,4,5,6,7])
print(arr[1:5])

