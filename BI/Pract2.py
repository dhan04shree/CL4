# Data Visualization from ETL Process (Corrected for your dataset)

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# EXTRACTION

df1 = pd.read_excel("Iris.xlsx")
df2 = pd.read_csv("iris_extra.csv")

df = pd.concat([df1, df2], ignore_index=True)

print("Extracted Data:")
print(df.head())

# TRANSFORMATION

# Remove missing values
df = df.dropna()

# Standardize column names
df.columns = df.columns.str.strip().str.lower()

print("\nColumns after cleaning:")
print(df.columns)

# LOADING

conn = sqlite3.connect("iris_visual.db")
df.to_sql("iris", conn, if_exists="replace", index=False)

print("\nData loaded into SQLite")


# 1. Bar Chart (Species Count)
species_count = df['species'].value_counts()

species_count.plot(kind='bar')
plt.title("Count of Each Species")
plt.xlabel("Species")
plt.ylabel("Count")
plt.show()


# 2. Scatter Plot (Sepal Length vs Petal Length)
plt.scatter(df['sepallengthcm'], df['petallengthcm'])
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.show()


# 3. Histogram (Sepal Length)
df['sepallengthcm'].hist()
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Frequency")
plt.show()


# 4. Box Plot (Outliers detection)
df[['sepallengthcm', 'petallengthcm']].plot(kind='box')
plt.title("Box Plot of Features")
plt.show()


# VERIFY DATABASE

cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM iris")
print("\nTotal rows in DB:", cursor.fetchone()[0])

conn.close()