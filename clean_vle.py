import pandas as pd

print("Loading Student VLE dataset...")

df = pd.read_csv("data/studentVle.csv")

print("Original records:", len(df))


df_cleaned = df.drop_duplicates()

print("Records after cleaning:", len(df_cleaned))
print("Duplicates removed:", len(df) - len(df_cleaned))


df_cleaned.to_csv("outputs/studentVle_clean.csv", index=False)

print("\nCleaned dataset saved successfully!")