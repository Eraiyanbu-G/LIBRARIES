import numpy as np

arr = np.array([12.5, 25.8, 0.0, -15.7, 50.9])

a=arr.astype(np.int32)
b=arr.astype(np.float32)
c=arr.astype(np.str_)
d=arr.astype(np.bool_)

print(a, a.dtype)
print(b, b.dtype)
print(c, c.dtype)
print(d, d.dtype)
print(arr, arr.dtype)


marks = np.array([["85", "90", "78"],
                  ["92", "88", "95"],
                  ["76", "82", "89"]])

m1=marks.astype(np.int32)
m2=marks.astype(np.float32)
print(marks)
print(m1)
print(m2)
print(marks.nbytes)
print(m1.nbytes)
print(m2.nbytes)
print(marks.dtype)
print(m1.dtype)
print(m2.dtype)
print(marks.shape)
print(m1.shape)
print(m2.shape)
