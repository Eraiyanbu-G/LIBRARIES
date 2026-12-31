import numpy as np

arr = np.arange(1, 25)

a=arr.reshape(4,6)
b=arr.reshape(6,4)
c=arr.reshape(2,3,4)
d=arr.reshape(3,4,2)
e=arr.reshape(-1, 8)
f=arr.reshape(4,-1)

print(arr)
print(a, "\n",a.shape)
print(b, "\n",b.shape)
print(c, "\n",c.shape)
print(d, "\n",d.shape)
print(e, "\n",e.shape)
print(f, "\n",f.shape)


arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

a=arr.flatten()
b=arr.ravel()
a[0]=100
print(arr)
print(a)
b[0]=200
print(arr)
print(b)