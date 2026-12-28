import pandas as pd
import numpy as np

# # list
# print(pd.__version__)
# a = [85, 90, 75, 95, 80]
# result = pd.Series(a)
# print(result)

# # dictionary
# marks = {
#     "Arun": 85,
#     "Kumar": 90,
#     "Priya": 75,
#     "Divya": 95
# }
# result = pd.Series(marks)
# print(result)

# # numpy array
# mark = np.array([85, 90, 75, 95, 80])
# result = pd.Series(mark)
# print(result)

# # custom index used
# mar = pd.Series(
#     [85, 90, 75, 95, 80],
#     index=["Arun", "Kumar", "Priya", "Divya", "Ravi"]
# )
# print(mar["Arun"])
# print(mar["Priya"])


# employees = {
#     "Arun": 85000,
#     "Kumar": 90000,
#     "Priya": 75000,
#     "Divya": 95000
# }
# emp = pd.Series(employees)
# print("EMPLOYEES:",emp)
# print("DIVYA'S SALARY:", emp.loc["Divya"])   #label based indexing
# print("POSITIONAL:", emp.iloc[[1, 3]])    #position based indexing
# print("HEAD:", emp.head(2))   #first certain values
# print("TAIL:", emp.tail(2))   #last certain values
# print("SUM:", emp.sum())    #total sum of all values
# print("AVERAGE:", emp.mean())    #average of all values
# print("MAX:", emp.max())
# print("MIN:", emp.min())
# print("FILTERED:", emp[emp>75000])   #filtering
# print("INDEX:", emp.index)
# print("VALUES:", emp.values)
# print("DTYPE:", emp.dtype)
# print("SHAPE:", emp.shape)    #dimensions of series
# print("SIZE:", emp.size)    #total number of elements in series



# marks = pd.Series([85, 90, 75, 85, 90, 60, 75, 95])
# mar=pd.Series(marks)
# print(mar.sort_values())
# print(mar.sort_values(ascending=False)) 
# print(mar.unique())
# print(mar.nunique())
# print(mar.value_counts())
# print(mar.idxmax())
# print(mar.idxmin())
# print(mar.median())
# print(mar.std())
# print(mar.astype(float))



