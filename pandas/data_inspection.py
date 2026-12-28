import pandas as pd

data = {
    "Area": [1200, 1500, 1800, 1000, 2000, 1600],
    "Bedrooms": [2, 3, 3, 2, 4, 3],
    "Age": [5, 10, 3, 15, 2, 7],
    "Location": ["Urban", "Urban", "Rural", "Rural", "Urban", "Rural"],
    "Price": [4500000, 6000000, 5500000, 3000000, 8500000, 5000000]
}

df = pd.DataFrame(data)

print(df)
print("head.....:", df.head())
print("tail.....:", df.tail())
print("info.....:", df.info())
print("shape.....:", df.shape)
print("describe.....:", df.describe())
print("describe (all.....):", df.describe(include='all'))
print("nunique.....:", df.nunique())
print("count.....:", df.count())
print("sample.....:", df.sample(n=3))
print("dtypes.....:", df.dtypes)
print("columns.....:", df.columns)
