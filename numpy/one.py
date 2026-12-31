import numpy as np

arr = np.array([10,20,30,40,50])
arr2=np.array([[1,2,3],[4,5,6],[7,8,9]])
arr3=np.zeros((3,4))
arr4=np.ones((2,5))
arr5=np.full((3,3),25)

print(arr,"\n",arr2,"\n",arr3,"\n",arr4,"\n",arr5)


a=np.arange(1,20+1)
b=np.arange(1,30+1,2)
c=np.arange(2,51,2)
d=np.linspace(0,100,11,dtype=int)
e=np.identity(4,dtype=int)
f=np.linspace(100,0,11,dtype=int)
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)