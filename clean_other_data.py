import pandas as pd
import os

files = [
    "assessments.csv",
    "courses.csv",
    "studentAssessment.csv",
    "studentInfo.csv",
    "studentRegistration.csv",
    "vle.csv"
]

os.makedirs("outputs", exist_ok=True)

for file in files:

    print("\nProcessing:", file)

    df = pd.read_csv("data/" + file)

    original = len(df)

    
    df = df.drop_duplicates()

    removed = original - len(df)

    
    output_name = file.replace(".csv", "_clean.csv")
    df.to_csv("outputs/" + output_name, index=False)

    print("Original records:", original)
    print("Records after cleaning:", len(df))
    print("Duplicates removed:", removed)
    print("Missing values preserved:", df.isnull().sum().sum())

print("\nAll datasets processed successfully!")