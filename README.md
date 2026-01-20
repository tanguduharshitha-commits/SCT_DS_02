🚢 Titanic Survival Analysis - Task 02
SkillCraft Technology Data Science Internship

📝 Project Overview
This project involves performing Data Cleaning and Exploratory Data Analysis (EDA) on the Titanic dataset from Kaggle. The goal is to explore relationships between variables (Age, Gender, Class) and identify trends that influenced survival outcomes.

🛠️ Data Cleaning Process
Before analysis, I prepared the dataset to ensure accuracy and consistency:
Age Imputation: Filled missing Age values with 30 to ensure all records could be used in grouping.
Handling Missing Data: Filled missing Embarked values with 'S'.
Feature Selection: Dropped unnecessary columns (Cabin, Ticket, Name) to focus on variables with higher predictive value.


📊 Exploratory Data Analysis (EDA)
I uncovered the following key insights through PivotTables and visualizations:
1. Survival by Gender
Insight: Females had a significantly higher survival count (233) compared to males (109).
Trend: This strongly supports the "women and children first" historical narrative.
2. Survival by Age Group
Insight: Children (0-10) showed a high survival rate.
Trend: The 30-40 age group was the most populous after data cleaning, reflecting the imputation of missing values.
3. Survival by Passenger Class
Insight: 1st Class passengers had the highest survival number (136), while 3rd Class passengers suffered the most casualties (372).

💻 Technologies Used
Excel: For data cleaning, PivotTables, and chart creation.
Python: Used for automated EDA with Pandas, Matplotlib, and Seaborn.
