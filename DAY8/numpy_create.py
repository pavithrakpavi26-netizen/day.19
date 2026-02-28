import numpy as np 
#1d array
arr = np.array([4,5,6,7,8])
print("1d Numpy Array:", arr)


#2D array
arr_2d = np.array([[4,5,6],[7,8,9]])
print("2D Numpy Array:\n",arr_2d)

#0d , 1d, 2d, 3d arrays
a = np.array(42)#0d array
b = np.array([4,5,6,7,8])#1d array
c = np.array([[4,5,6],[7,8,9]])#2d array
d = np.array([[[4,5,6],[7,8,9]],[[10,11,12],[13,14,15]]])#3d array
print("\n",a)
print("\n",b)
print("\n",c)
print("\n",d)
print(a.ndim)#0d
print(b.ndim)#1d
print(c.ndim)#2d
print(d.ndim)#3d
