#Import data from different Sources such as (Excel, Sql Server, Oracle etc.) and load in targeted system.

import pandas as pd

# Source 1: Excel
df1 = pd.read_excel("Iris.xlsx")

# Source 2: CSV
df2 = pd.read_csv("iris_extra.csv")

print("Excel Data:")
print(df1.head())

print("\nCSV Data:")
print(df2.head())

print("Excel rows:", len(df1))
print("CSV rows:", len(df2))

# Combine both datasets
df = pd.concat([df1, df2], ignore_index=True)

# Remove missing values
df = df.dropna()

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("\nCombined Cleaned Data:")
print(df.head())

import sqlite3

conn = sqlite3.connect("iris_multi.db")

df.to_sql("iris", conn, if_exists="replace", index=False)

print("Data loaded into SQLite!")

cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM iris")
print("Total rows:", cursor.fetchone()[0])

cursor.execute("SELECT * FROM iris LIMIT 5")
for row in cursor.fetchall():
    print(row)