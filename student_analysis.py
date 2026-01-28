import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV
df = pd.read_csv("StudentsPerformance.csv")

# Step 1: Rename columns
df.columns = ['gender', 'ethnicity', 'parent_education', 'lunch', 'test_prep', 'math_score', 'reading_score', 'writing_score']

# Step 2: Check columns and first few rows
print("Columns:", df.columns)
print("\nFirst 5 rows:")
print(df.head())

# Step 3: Basic statistics
print("\nAverage Scores:")
print(df[['math_score','reading_score','writing_score']].mean())

print("\nMax Scores:")
print(df[['math_score','reading_score','writing_score']].max())

print("\nMin Scores:")
print(df[['math_score','reading_score','writing_score']].min())

print("\nAverage Scores by Gender:")
print(df.groupby('gender')[['math_score','reading_score','writing_score']].mean())

# Step 4: Visualizations
plt.figure(figsize=(8,5))
plt.hist(df['math_score'], bins=10, color='skyblue', edgecolor='black')
plt.title("Distribution of Math Scores")
plt.xlabel("Score")
plt.ylabel("Number of Students")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x='gender', y='writing_score', data=df, palette='pastel')
plt.title("Writing Scores by Gender")
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df['math_score'], df['reading_score'], color='green')
plt.title("Math Score vs Reading Score")
plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.show()

print("\n✅ First CSV Project Completed Successfully!")
