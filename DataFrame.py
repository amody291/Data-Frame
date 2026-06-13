import pandas as pd 
df = pd.DataFrame({
    "Name":["John","George"],
    "Age":[67,89],
    "City":["New York","Los Angeles"]
})

print(df)
print(df.head())
print(df.shape)
print(df.info())

df = pd.read_csv("titanic.csv")

print(df)
print()
print(df.head())
print()
print(df.shape)
print()
print(df.info())
print()
print(df.tail())
print()
print(df.dtypes)
print()
print(df.describe())
print()

print()