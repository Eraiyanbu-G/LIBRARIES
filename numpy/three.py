import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
print(arr[0])
print(arr[-1])
print(arr[4])
print(arr[2:6])
print(arr[::2])
print(arr[1::2])
print(arr[::-1])
print(arr[-3::])


arr1 = np.array([[10, 20, 30, 40],
                [50, 60, 70, 80],
                [90, 100, 110, 120],
                [130, 140, 150, 160]])
print(arr1[1, 2])
print(arr1[3, 2])
print(arr1[1,:])
print(arr1[:, 2])
print(arr1[0:2, :])
print(arr1[:, 2:])
print(arr1[1:3, 1:3])
print(arr1[::-1,:])
print(arr1[:,::-1])
print(arr1[::-1, ::-1])
print(arr1[::2, ::2])
print(arr1.T)

