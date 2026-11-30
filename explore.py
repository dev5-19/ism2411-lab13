"""

SELF-ASSESSMENT
1. A boolean filter checks each row to see if it matches a condition. If the condition is True, the row is kept. If it is False, the row is not kept.

2. df["revenue"] gives one column as a Series. df[["revenue"]] keeps it as a DataFrame. This matters when you need the result to stay as a DataFrame.

3. I would choose pandas because it makes it easy to work with a lot of data quickly. You can filter, sort, calculate, and save data with a few lines of code.

"""

import pandas as pd

# Exercise 1 
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2 
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# Exercise 3 
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

# Exercise 4 
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5 
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# Exercise 6 
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7 
selected = df[["region", "product", "revenue"]]
print(selected.shape)

# Exercise 8
df.to_csv("data/explored.csv", index=False)