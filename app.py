import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, URL

st.set_page_config(
    page_title="Academic Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Academic Performance & Early-Support Insights")
st.write("Student performance and learning engagement analysis")


st.sidebar.header("Database Connection")

password = st.sidebar.text_input(
    "PostgreSQL Password",
    type="password"
)

if not password:
    st.info("Enter your PostgreSQL password in the sidebar.")
    st.stop()

try:
    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username="postgres",
        password=password,
        host="localhost",
        port=5432,
        database="oulad_academic_performance_db"
    )

    engine = create_engine(connection_url)

    df = pd.read_sql(
        "SELECT * FROM student_performance",
        engine
    )

    st.sidebar.success("Database connected!")

except Exception as e:
    st.error(f"Database connection failed: {e}")
    st.stop()


st.sidebar.header("Filters")

modules = ["All"] + sorted(df["code_module"].unique().tolist())

selected_module = st.sidebar.selectbox(
    "Select Module",
    modules
)

if selected_module != "All":
    df = df[df["code_module"] == selected_module]


st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", f"{len(df):,}")

avg_score = df["average_score"].mean()
col2.metric(
    "Average Assessment Score",
    f"{avg_score:.2f}" if pd.notna(avg_score) else "N/A"
)

avg_clicks = df["learning_activity_clicks"].mean()
col3.metric(
    "Average Learning Clicks",
    f"{avg_clicks:.2f}" if pd.notna(avg_clicks) else "N/A"
)

st.divider()


st.subheader("Student Final Result Distribution")

result_counts = df["final_result"].value_counts()

st.bar_chart(result_counts)


st.subheader("Academic Performance by Module")

module_performance = (
    df.groupby("code_module")["average_score"]
    .mean()
    .dropna()
)

st.bar_chart(module_performance)


st.subheader("Learning Engagement by Final Result")

engagement = df.groupby("final_result").agg(
    Average_Clicks=("learning_activity_clicks", "mean"),
    Average_Score=("average_score", "mean")
).round(2)

st.dataframe(engagement, use_container_width=True)


st.subheader("Students Requiring Academic Review")

eligible = df[
    df["average_score"].notna() &
    df["learning_activity_clicks"].notna()
].copy()

if not eligible.empty:

    score_limit = eligible["average_score"].quantile(0.25)
    activity_limit = eligible["learning_activity_clicks"].quantile(0.25)

    support_students = eligible[
        (eligible["average_score"] <= score_limit) &
        (eligible["learning_activity_clicks"] <= activity_limit)
    ]

    st.write(
        f"Students with scores at or below {score_limit:.2f} "
        f"and learning clicks at or below {activity_limit:.2f}: "
        f"{len(support_students)}"
    )

    st.dataframe(
        support_students[
            [
                "id_student",
                "code_module",
                "average_score",
                "learning_activity_clicks",
                "final_result"
            ]
        ].head(20),
        use_container_width=True
    )

else:
    st.info("No eligible student records available.")

st.caption(
    "Note: Learning clicks represent recorded VLE activity, "
    "not physical classroom attendance. The support shortlist "
    "is an indicator for faculty review, not a prediction."
)