import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

print("Starting data transformation...")


students = pd.read_csv("outputs/studentInfo_clean.csv")


registration = pd.read_csv("outputs/studentRegistration_clean.csv")


assessments = pd.read_csv("outputs/assessments_clean.csv")
student_assessment = pd.read_csv("outputs/studentAssessment_clean.csv")


assessment_data = student_assessment.merge(
    assessments,
    on="id_assessment",
    how="left"
)


assessment_summary = assessment_data.groupby(
    ["id_student", "code_module", "code_presentation"]
).agg(
    average_score=("score", "mean"),
    assessment_attempts=("id_assessment", "count")
).reset_index()


final_data = students.merge(
    registration,
    on=["id_student", "code_module", "code_presentation"],
    how="left"
)


final_data = final_data.merge(
    assessment_summary,
    on=["id_student", "code_module", "code_presentation"],
    how="left"
)


print("Processing VLE activity...")

vle_summary = []

for chunk in pd.read_csv(
    "outputs/studentVle_clean.csv",
    chunksize=500000
):

    summary = chunk.groupby(
        ["id_student", "code_module", "code_presentation"]
    ).agg(
        learning_activity_clicks=("sum_click", "sum"),
        activity_records=("id_site", "count")
    ).reset_index()

    vle_summary.append(summary)

vle_data = pd.concat(vle_summary)

vle_data = vle_data.groupby(
    ["id_student", "code_module", "code_presentation"]
).agg(
    learning_activity_clicks=("learning_activity_clicks", "sum"),
    activity_records=("activity_records", "sum")
).reset_index()


final_data = final_data.merge(
    vle_data,
    on=["id_student", "code_module", "code_presentation"],
    how="left"
)


final_data.to_csv(
    "outputs/integrated_student_data.csv",
    index=False
)

print("\nData integration completed!")
print("Total student records:", len(final_data))
print("Total columns:", len(final_data.columns))
print("Output saved: outputs/integrated_student_data.csv")