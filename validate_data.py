import pandas as pd

df = pd.read_csv("outputs/integrated_student_data.csv")

print("INTEGRATED DATASET VALIDATION")
print("-" * 40)

print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

print("\nDuplicate records:", df.duplicated().sum())

print("\nMissing values:")
print(df.isnull().sum())

print("\nFirst 5 records:")
print(df.head())

print("\nDataset validation completed!")