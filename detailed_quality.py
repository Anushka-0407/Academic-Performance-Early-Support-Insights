import pandas as pd

files = [
    "assessments.csv",
    "courses.csv",
    "studentAssessment.csv",
    "studentInfo.csv",
    "studentRegistration.csv",
    "vle.csv"
]

for file in files:
    df = pd.read_csv("data/" + file)

    print("\n" + "=" * 45)
    print("DATASET:", file)
    print("=" * 45)

    missing = df.isnull().sum()
    print("\nMissing values by column:")
    print(missing[missing > 0])

    print("\nDuplicate records:", df.duplicated().sum())