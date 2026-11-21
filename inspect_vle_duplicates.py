import pandas as pd

df = pd.read_csv("data/studentVle.csv")

duplicates = df[df.duplicated(keep=False)]

print("Total records:", len(df))
print("Duplicate records:", df.duplicated().sum())

print("\nFirst 10 duplicate records:")
print(duplicates.head(10))

print("\nDuplicate records by module:")
print(duplicates["code_module"].value_counts())