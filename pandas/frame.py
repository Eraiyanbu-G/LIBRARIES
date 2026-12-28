import pandas as pd
import numpy as np

# # DATAFRAME
# students = {
#     "Name": ["Arun", "Kumar", "Priya", "Divya"],
#     "Dept": ["IT", "HR", "IT", "FINANCE"],
#     "Salary": [8500, 9000, 7500, 9500],
#     "Experience":[2,4,5,3]
# }

# df = pd.DataFrame(students, index=["E101","E102","E103","E104"])

# print(df)

# # nested list
# employees = [
#     ["Arun", "IT", 8500, 2],
#     ["Kumar", "HR", 9000, 4],
#     ["Priya", "IT", 7500, 5],
#     ["Divya", "FINANCE", 9500, 3]
# ]

# df = pd.DataFrame(
#     employees,
#     columns=["Name", "Dept", "Salary", "Experience"],
#     index=["E101", "E102", "E103", "E104"]
# )

# print(df)

# list of dictionaries
employees = [
    {"Name": "Arun", "Dept": "IT", "Salary": 8500, "Experience": 2},
    {"Name": "Kumar", "Dept": "HR", "Salary": 9000, "Experience": 4},
    {"Name": "Priya", "Dept": "IT", "Salary": 7500, "Experience": 5},
    {"Name": "Divya", "Dept": "FINANCE", "Salary": 9500, "Experience": 3}
]

df = pd.DataFrame(
    employees,
    index=["E101", "E102", "E103", "E104"]
)

print(df)

print(df.index)
print(df.columns)
print(df.values)
print(df.dtypes)
print(df.shape)
print(df.size)
print(df.ndim)
print(df.empty)
print(df.axes)
print(df.T)
