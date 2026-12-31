import numpy as np

marks = np.array([85, 45, 92, 67, 78, 35, 95, 60, 88, 72])

print("Total:", np.sum(marks))
print("Average:", np.mean(marks))
print("Median:", np.median(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))
print("Highest index:", np.argmax(marks))
print("Lowest index:", np.argmin(marks))
print("Variance:", np.var(marks))
print("Standard deviation:", np.std(marks))
print("Range:", np.ptp(marks))
print("25th percentile:", np.percentile(marks, 25))
print("50th percentile:", np.percentile(marks, 50))
print("75th percentile:", np.percentile(marks, 75))


actual = np.array([100, 150, 200, 250, 300])
predicted = np.array([110, 140, 215, 240, 290])

# Calculate prediction errors
error = actual - predicted
absolute_error = np.abs(error)
squared_error = np.square(error)
ape = absolute_error / actual * 100

# Calculate evaluation metrics
mae = np.mean(absolute_error)
mse = np.mean(squared_error)
rmse = np.sqrt(mse)
mape = np.mean(ape)

# Display results
print("MAE:", np.round(mae, 2))
print("MSE:", np.round(mse, 2))
print("RMSE:", np.round(rmse, 2))
print("MAPE:", np.round(mape, 2), "%")