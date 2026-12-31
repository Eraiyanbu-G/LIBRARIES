import numpy as np

a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])
b = np.array([2, 4, 6])
c = np.array([[10],
              [20],
              [30]])

d=a+100
e=a*5
f=b+a
g=a*b
h=c+a
I=a*c
print(d, d.shape)
print(e, e.shape)
print(f, f.shape)
print(g, g.shape)
print(h, h.shape)
print(I, I.shape)


marks = np.array([[75, 80, 85],
                  [60, 70, 90],
                  [85, 90, 95],
                  [55, 65, 75]])

subject_bonus = np.array([5, 3, 2])
student_bonus = np.array([2, 4, 1, 5])

c=marks+5
d=marks+subject_bonus
e=student_bonus.reshape(4, 1)
f=marks+e
g=f+subject_bonus
print(c)
print(d)
print(e)
print(f)
print(g)
print(c.shape)
print(d.shape)
print(e.shape)
print(f.shape)
print(g.shape)