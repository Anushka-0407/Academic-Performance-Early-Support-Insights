# Academic Performance and Early-Support Insights

## 1. Project Overview

Academic Performance and Early-Support Insights is a Data Engineering mini-project developed to analyse student academic performance and online learning engagement.

The project uses the Open University Learning Analytics Dataset (OULAD). It applies data engineering techniques such as data cleaning, transformation, integration, validation and database loading.

The processed data is stored in PostgreSQL and analysed using SQL. An interactive dashboard developed using Streamlit presents important academic insights and helps identify students who may require additional academic review.

## 2. Project Objectives

- To collect and process educational datasets.
- To perform data quality assessment.
- To identify and remove duplicate records.
- To analyse missing values.
- To clean and transform educational data.
- To integrate multiple datasets into one structured dataset.
- To store processed data in PostgreSQL.
- To perform SQL-based analysis.
- To develop an interactive dashboard.
- To identify students who may benefit from academic support.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical operations |
| PostgreSQL | Database storage |
| SQL | Data analysis |
| SQLAlchemy | Database connectivity |
| Streamlit | Dashboard development |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Git and GitHub | Version control |

## 4. Dataset Description

The project uses the Open University Learning Analytics Dataset (OULAD).

The dataset contains seven CSV files:

1. assessments.csv
2. courses.csv
3. studentAssessment.csv
4. studentInfo.csv
5. studentRegistration.csv
6. studentVle.csv
7. vle.csv

These datasets contain anonymised student information, assessment records, registration details, course information and online learning activities.

## 5. Data Engineering Workflow

The project follows these processing stages:

1. Data Collection
2. Data Quality Assessment
3. Duplicate Detection
4. Data Cleaning
5. Data Transformation
6. Dataset Integration
7. Data Validation
8. PostgreSQL Database Loading
9. SQL Analysis
10. Streamlit Dashboard Development

## 6. Data Processing Results

| Parameter | Result |
|---|---:|
| Original Student VLE Records | 10,655,280 |
| Duplicate Records Removed | 787,170 |
| Cleaned Student VLE Records | 9,868,110 |
| Integrated Student Records | 32,593 |
| Integrated Dataset Columns | 18 |
| Duplicate Integrated Records | 0 |

## 7. Database Details

**Database Name:** `oulad_academic_performance_db`

**Table Name:** `student_performance`

**Database:** PostgreSQL

The integrated dataset is loaded into PostgreSQL using Python and SQLAlchemy.

## 8. Dashboard Features

The Streamlit dashboard provides the following features:

- Total number of students.
- Average assessment score.
- Average learning activity clicks.
- Final-result distribution.
- Module-wise academic performance.
- Learning engagement analysis.
- Students requiring academic review.
- Module-wise filtering.

## 9. SQL Analysis

The following analytical operations are performed:

- Module-wise student count and average assessment score.
- Final-result distribution.
- Learning engagement analysis by final result.
- Identification of students in the bottom quartile of academic performance.
- Identification of students with both low academic scores and low online engagement.

## 10. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/An
