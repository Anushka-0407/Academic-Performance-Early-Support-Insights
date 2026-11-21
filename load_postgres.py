import pandas as pd
from sqlalchemy import create_engine, URL
from getpass import getpass

print("Connecting to PostgreSQL...")

password = getpass("Enter your PostgreSQL password: ")

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="oulad_academic_performance_db"
)

engine = create_engine(connection_url)


with engine.connect() as connection:
    print("Database connected successfully!")


df = pd.read_csv("outputs/integrated_student_data.csv")

print("Loading student records...")

df.to_sql(
    "student_performance",
    engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully!")
print("Total records uploaded:", len(df))