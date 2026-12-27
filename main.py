import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("forestfires.csv")

# Displaying first 5 rows
print(df.head())

# Check duplicate rows
print("Duplicate rows:")
print(df.duplicated().sum())

# Check duplicate columns
print("Duplicate columns:")
print(df.columns[df.columns.duplicated()])

# Remove duplicates
df = df.drop_duplicates()
df = df.loc[:, ~df.columns.duplicated()]

# Check forest area
print("Total burned area:")
print(df["area"].sum())

print("Average burned area:")
print(df["area"].mean())

print("Maximum burned area:")
print(df["area"].max())

print("Minimum burned area:")
print(df["area"].min())

# Calculate monthly burned area

monthly_area = df.groupby("month")["area"].sum()
print(monthly_area)

# Monthly forest fire bar graph

months = ["jan", "feb", "mar", "apr", "may", "jun",
          "jul", "aug", "sep", "oct", "nov", "dec"]

monthly_area = monthly_area.reindex(months)
monthly_area.plot(kind="bar")

plt.title("Monthly Forest Fire Area")
plt.xlabel("Months")
plt.ylabel("Burned Area (hectares)")
plt.show()