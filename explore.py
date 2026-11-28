"""
1. A boolean filter checks a true-or-false rule on every row in a table and keeps only the rows where the rule is true, hiding the rest.

2. df["revenue"] with single brackets gives you a single list of values (a Series), while df[["revenue"]] with double brackets gives you a mini table with one column (a DataFrame). This matters when you want to select multiple columns at once or use a tool that specifically needs a table instead of a plain list.

3. Unlike Excel, which slows down on big files and requires clicking through the same steps manually every time, pandas handles thousands of rows instantly and saves all your steps in a script that you can re-run in one second whenever the data updates.
"""

import pandas as pd

print("--- Exercise 1 ---")
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("--- Exercise 2 ---")
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

print("--- Exercise 3 ---")
top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)

print("--- Exercise 4 ---")
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

print("--- Exercise 5 ---")
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

print("--- Exercise 6 ---")
print(df['region'].unique())
print(df['region'].value_counts())

print("--- Exercise 7 ---")
subset_df = df[['region', 'product', 'revenue']]
print(subset_df.shape)

print("--- Exercise 8 ---")
df.to_csv('data/explored.csv', index=False)
print("Saved data/explored.csv")