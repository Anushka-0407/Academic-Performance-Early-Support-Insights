import pandas as pd
import os


files = {
    "Assessments": "data/assessments.csv",
    "Courses": "data/courses.csv",
    "Student Assessment": "data/studentAssessment.csv",
    "Student Information": "data/studentInfo.csv",
    "Student Registration": "data/studentRegistration.csv",
    "Student VLE Activity": "data/studentVle.csv",
    "VLE Information": "data/vle.csv"
}


os.makedirs("reports", exist_ok=True)

report = []

for name, path in files.items():

    df = pd.read_csv(path)

    print("\n" + "=" * 50)
    print("DATA QUALITY REPORT:", name)
    print("=" * 50)

    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:", df.duplicated().sum())

    print("\nColumn Data Types:")
    print(df.dtypes)

    report.append({
        "Dataset": name,
        "Total Records": len(df),
        "Total Columns": len(df.columns),
        "Missing Values": df.isnull().sum().sum(),
        "Duplicate Records": df.duplicated().sum()
    })


report_df = pd.DataFrame(report)
report_df.to_csv("reports/data_quality_report.csv", index=False)

print("\nData quality assessment completed!")
print("Report saved in reports/data_quality_report.csv")