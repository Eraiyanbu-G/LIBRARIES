import numpy as np

a = np.array([15, 25, 35, 45, 55])
b = np.array([2, 3, 4, 5, 6])

print(a+b)
print(b-a)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**2)
print(a**3)
print(a+10)
print(b*5)

print("****")
employees = np.array(["Arun", "Kumar", "Priya", "Divya"])
salary = np.array([25000, 30000, 35000, 40000])
bonus_percentage = np.array([10, 15, 12, 20])

ba=salary*bonus_percentage/100
gross=salary+ba
tax=5/100*gross
net=gross-tax
total=net*12
print(ba)
print(gross)
print(tax)
print(net)
print(total)