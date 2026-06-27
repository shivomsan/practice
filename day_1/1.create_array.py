import numpy as np

#create a simple array
var1=np.array([1,2,3,4,5,6,4,5])
print(var1)

#dtype
print(var1.dtype)

# multidimensional_array
var2=np.array([[1,2,3,4,5,6],[7,8,9,10,11,12],[12,13,45,45,64,52]])
print(var2)

# get dimensions of array
print("Dimensions of array 1:" , var1.ndim)
print("Dimensions of array 2:" ,var2.ndim)

#shape of array
print(var1.shape)
print(var2.shape)

#size of array
print("Size of the array is :",var1.size)
print("Size of the array is :",var2.size)

#Memory of array
print("Memory used by array:",var1.nbytes)
print("Memory used by array:",var2.nbytes)

