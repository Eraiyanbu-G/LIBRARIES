import numpy as np

arr=np.array([[10, 20, 30, 40],
 [50, 60, 70, 80],
 [90, 100, 110, 120]],dtype=np.int32)
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
print(arr.itemsize)
print(arr.nbytes)


a=np.array([10, 20, 30, 40, 50],dtype=np.int8)
b=np.array([10, 20, 30, 40, 50],dtype=np.int32)
c=np.array([10, 20, 30, 40, 50],dtype=np.int64)
print(a.dtype,a.itemsize,a.size,a.nbytes)
print(b.dtype,b.itemsize,b.size,b.nbytes)
print(c.dtype,c.itemsize,c.size,c.nbytes)