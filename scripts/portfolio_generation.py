import os
import pandas as pd

# ============================================
# PROJECT DETAILS
# ============================================

PROJECT_NAME = "Apex Internship Portfolio"

TASK1_REPO = "YOUR_TASK1_REPO_LINK"
TASK2_REPO = "YOUR_TASK2_REPO_LINK"
TASK3_REPO = "YOUR_TASK3_REPO_LINK"
TASK4_REPO = "YOUR_TASK4_REPO_LINK"

# ============================================
# DATASET PATH
# ============================================

DATASET_PATH = "../dataset/cleaned_walmart_sales.xlsx"

# ============================================
# CREATE FOLDERS
# ============================================

os.makedirs("../reports", exist_ok=True)
os.makedirs("../portfolio", exist_ok=True)

# ============================================
# LOAD DATASET
# ============================================

try:
    df = pd.read_excel(DATASET_PATH)

    print("Dataset Loaded Successfully")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    dataset_summary = f"""
DATASET SUMMARY

Dataset Name:
cleaned_walmart_sales.xlsx

Total Rows:
{df.shape[0]}

Total Columns:
{df.shape[1]}

Column Names:
{', '.join(df.columns)}

Missing Values:
{df.isnull().sum().to_string()}

Data Types:
{df.dtypes.to_string()}
"""

    with open("../reports/dataset_summary.txt", "w") as f:
        f.write(dataset_summary)

    print("Dataset Summary Generated")

except Exception as e:
    print("Dataset Error:", e)

# ============================================
# INTERNSHIP SUMMARY
# ============================================

summary = """
DATA ANALYTICS INTERNSHIP SUMMARY

Dataset Used:
cleaned_walmart_sales.xlsx

Task 1:
Data Immersion & Wrangling

Task 2:
Exploratory Data Analysis & Business Intelligence

Task 3:
Deep-Dive Analysis & Interactive Dashboarding

Task 4:
Data Storytelling & Statistical Validation

Task 5:
Capstone Integration & Portfolio Finalization

This internship provided end-to-end experience
in data analytics, from data cleaning and
exploration to dashboarding and storytelling.
"""

with open("../reports/internship_summary.txt", "w") as f:
    f.write(summary)

print("Internship Summary Generated")

# ============================================
# SKILLS SUMMARY
# ============================================

skills = """
TECHNICAL SKILLS

Python
Pandas
NumPy
Matplotlib
Seaborn
SQL
SQLite
Data Cleaning
EDA
Dashboarding
Statistical Analysis
Hypothesis Testing
GitHub
Streamlit

BUSINESS SKILLS

Data Storytelling
Business Intelligence
KPI Analysis
Insight Generation
Decision Making
"""

with open("../reports/skills_summary.txt", "w") as f:
    f.write(skills)

print("Skills Summary Generated")

# ============================================
# REFLECTION
# ============================================

reflection = """
INTERNSHIP REFLECTION

Throughout this internship I gained practical
experience working on Walmart Sales data.

I learned how to clean data, perform
exploratory analysis, generate insights,
build dashboards, validate findings
statistically, and present business stories.

The internship strengthened both technical
and analytical skills while improving
problem-solving abilities.
"""

with open("../reports/project_reflection.txt", "w") as f:
    f.write(reflection)

print("Reflection Generated")

# ============================================
# FINAL PRESENTATION CONTENT
# ============================================

presentation = """
SLIDE 1
Internship Overview

SLIDE 2
Task 1 - Data Wrangling

SLIDE 3
Task 2 - EDA & Business Intelligence

SLIDE 4
Task 3 - Interactive Dashboarding

SLIDE 5
Task 4 - Data Storytelling &
Statistical Validation

SLIDE 6
Technical Skills Learned

SLIDE 7
Business Insights

SLIDE 8
Challenges & Learnings

SLIDE 9
Project Outcomes

SLIDE 10
Thank You
"""

with open("../portfolio/final_presentation_content.txt", "w") as f:
    f.write(presentation)

print("Presentation Content Generated")

# ============================================
# LINKEDIN POST
# ============================================

linkedin = f"""
Excited to share the completion of my
Data Analytics Internship Portfolio.

Dataset Used:
cleaned_walmart_sales.xlsx

Over the course of the internship, I worked on:

• Data Wrangling
• Exploratory Data Analysis
• Business Intelligence
• Interactive Dashboarding
• Statistical Validation
• Data Storytelling

Portfolio Repositories:

Task 1:
{TASK1_REPO}

Task 2:
{TASK2_REPO}

Task 3:
{TASK3_REPO}

Task 4:
{TASK4_REPO}

This experience strengthened my skills in
Python, SQL, Data Visualization, Dashboarding,
and Business Analytics.

#DataAnalytics #Python #SQL
#BusinessIntelligence #ApexPlanet
"""

with open("../portfolio/linkedin_post.txt", "w") as f:
    f.write(linkedin)

print("LinkedIn Post Generated")

# ============================================
# PORTFOLIO README
# ============================================

portfolio_readme = f"""
# {PROJECT_NAME}

## Dataset Used

cleaned_walmart_sales.xlsx

## Internship Portfolio

### Task 1
Data Immersion & Wrangling

Repository:
{TASK1_REPO}

### Task 2
EDA & Business Intelligence

Repository:
{TASK2_REPO}

### Task 3
Deep-Dive Analysis & Interactive Dashboarding

Repository:
{TASK3_REPO}

### Task 4
Data Storytelling & Statistical Validation

Repository:
{TASK4_REPO}

## Skills Demonstrated

- Python
- Pandas
- NumPy
- SQL
- Data Cleaning
- Data Visualization
- Dashboarding
- Statistical Analysis
- Business Intelligence
- Data Storytelling

## Outcome

Successfully completed an end-to-end
Data Analytics Internship Portfolio using
the Walmart Sales Dataset.
"""

with open("../portfolio/portfolio_readme.md", "w") as f:
    f.write(portfolio_readme)

print("Portfolio README Generated")

# ============================================
# ROOT README
# ============================================

with open("../README.md", "w") as f:
    f.write(portfolio_readme)

print("README Generated")

print("\nTASK 5 COMPLETED SUCCESSFULLY")