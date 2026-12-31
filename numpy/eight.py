import numpy as np

a = np.array([1, 4, 9, 16, 25])
b = np.array([-12.75, -5.25, 0.0, 8.65, 15.85])
c = np.array([1, 10, 100, 1000])

print("Square root:", np.sqrt(a))
print(np.cbrt(a))
print("Square:", np.square(a))
print(np.power(a, 3))
print("Absolute:", np.abs(b))
print("Round:", np.round(b, 1))
print("Floor:", np.floor(b))
print("Ceil:", np.ceil(b))
print("Truncate:", np.trunc(b))
print(np.exp(a))
print(np.log(c))
print(np.log2(c))
print(np.log10(c))


print("********")

actual = np.array([100, 150, 200, 250, 300])
predicted = np.array([110, 140, 215, 240, 290])

error = actual - predicted
absolute_error = np.abs(error)
squared_error = np.square(error)
ape = absolute_error / actual * 100
rounded_error = np.round(ape, 2)

print(error)
print(absolute_error)
print(squared_error)
print(ape)
print(rounded_error)