import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
# Replace 'train.csv' with your actual file path
df = pd.read_csv('train.csv')

# 2. Data Cleaning
# Fill missing Age values with the average (same as you did in Excel)
df['Age'] = df['Age'].fillna(df['Age'].mean())

# Fill missing Embarked with 'S' and drop messy columns
df['Embarked'] = df['Embarked'].fillna('S')
df.drop(['Cabin', 'Ticket', 'Name'], axis=1, inplace=True)

# 3. Exploratory Data Analysis (EDA)
sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 5))

# Chart 1: Survival Analysis by Gender
plt.subplot(1, 2, 1)
sns.countplot(data=df, x='Sex', hue='Survived', palette='viridis')
plt.title('Survival Analysis by Gender')
plt.legend(title='Survived', labels=['No', 'Yes'])

# Chart 2: Survival by Age Group
plt.subplot(1, 2, 2)
# Creating age bins (0-10, 10-20, etc.)
df['AgeGroup'] = pd.cut(df['Age'], bins=[0, 10, 20, 30, 40, 50, 60, 70, 80])
sns.countplot(data=df, x='AgeGroup', hue='Survived', palette='magma')
plt.title('Survival by Age Group')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# 4. Print Insights
print(f"Total Survivors: {df['Survived'].sum()}")
print(df.groupby('Sex')['Survived'].value_counts())
