# =========================================================
# ApexPlanet Task 1 - Data Immersion & Wrangling
# Walmart Sales Data Cleaning Project
# =========================================================

# =========================
# IMPORT LIBRARIES
# =========================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("========================================")
print("SCRIPT STARTED")
print("ApexPlanet Task 1")
print("========================================")


# =========================================================
# STEP 1 - LOAD DATASET
# =========================================================

print("\nLoading Dataset...\n")

# Load CSV file
df = pd.read_csv("../data/raw/Walmart_Sales.csv")

print("Dataset Loaded Successfully!\n")


# =========================================================
# STEP 2 - DISPLAY FIRST 5 ROWS
# =========================================================

print("========================================")
print("FIRST 5 ROWS")
print("========================================")

print(df.head())


# =========================================================
# STEP 3 - DATASET INFORMATION
# =========================================================

print("\n========================================")
print("DATASET INFORMATION")
print("========================================")

df.info()


# =========================================================
# STEP 4 - MISSING VALUES
# =========================================================

print("\n========================================")
print("MISSING VALUES")
print("========================================")

print(df.isnull().sum())


# =========================================================
# STEP 5 - DUPLICATE ROWS
# =========================================================

print("\n========================================")
print("DUPLICATE ROWS")
print("========================================")

duplicates = df.duplicated().sum()

print("Number of Duplicate Rows:", duplicates)


# =========================================================
# STEP 6 - REMOVE DUPLICATES
# =========================================================

df.drop_duplicates(inplace=True)

print("\nDuplicates Removed Successfully!")


# =========================================================
# STEP 7 - CONVERT DATE COLUMN
# =========================================================

print("\nConverting Date Column...")

# IMPORTANT FIX
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

print("Date Column Converted Successfully!")


# =========================================================
# STEP 8 - FEATURE ENGINEERING
# =========================================================

print("\nCreating New Columns...")

# Create Month Column
df['Month'] = df['Date'].dt.month

# Create Year Column
df['Year'] = df['Date'].dt.year

# Create Day Column
df['Day'] = df['Date'].dt.day

print("Feature Engineering Completed!")


# =========================================================
# STEP 9 - STATISTICAL SUMMARY
# =========================================================

print("\n========================================")
print("STATISTICAL SUMMARY")
print("========================================")

print(df.describe())


# =========================================================
# STEP 10 - OUTLIER DETECTION
# =========================================================

print("\nGenerating Boxplot...")

plt.figure(figsize=(10, 5))

sns.boxplot(x=df['Weekly_Sales'])

plt.title("Boxplot of Weekly Sales")

# Save boxplot image
plt.savefig("../screenshots/weekly_sales_boxplot.png")

print("Boxplot Saved Successfully!")


# =========================================================
# STEP 11 - FINAL CLEANED DATASET
# =========================================================

print("\n========================================")
print("FINAL CLEANED DATASET")
print("========================================")

print(df.head())


# =========================================================
# STEP 12 - SAVE CLEANED DATASET
# =========================================================

print("\nSaving Cleaned Dataset...")

df.to_csv("../data/cleaned/cleaned_walmart_sales.csv", index=False)

print("Cleaned Dataset Saved Successfully!")


# =========================================================
# STEP 13 - SAVE SUMMARY REPORT
# =========================================================

print("\nSaving Statistical Summary Report...")

summary = df.describe()

summary.to_csv("../reports/data_summary.csv")

print("Summary Report Saved Successfully!")


# =========================================================
# STEP 14 - CREATE DATA DICTIONARY
# =========================================================

print("\nCreating Data Dictionary Excel File...")

# Create Data Dictionary DataFrame
data_dictionary = pd.DataFrame({
    "Column Name": [
        "Store",
        "Date",
        "Weekly_Sales",
        "Holiday_Flag",
        "Temperature",
        "Fuel_Price",
        "CPI",
        "Unemployment",
        "Month",
        "Year",
        "Day"
    ],

    "Data Type": [
        "Integer",
        "Date",
        "Float",
        "Integer",
        "Float",
        "Float",
        "Float",
        "Float",
        "Integer",
        "Integer",
        "Integer"
    ],

    "Description": [
        "Store ID",
        "Weekly sales date",
        "Weekly sales amount",
        "Holiday indicator",
        "Temperature value",
        "Fuel price",
        "Consumer Price Index",
        "Unemployment rate",
        "Extracted month from Date",
        "Extracted year from Date",
        "Extracted day from Date"
    ]
})

# Save Excel file
data_dictionary.to_excel(
    "../reports/data_dictionary.xlsx",
    index=False
)

print("Data Dictionary Created Successfully!")


# =========================================================
# STEP 15 - CREATE README FILE
# =========================================================

print("\nCreating README File...")

readme_content = """
# ApexPlanet Task 1 - Data Immersion & Wrangling

## Project Objective
The objective of this project is to clean and prepare Walmart sales data for analysis.

## Dataset Used
Walmart Sales Dataset

## Tasks Performed
- Data loading using Pandas
- Dataset inspection
- Missing value analysis
- Duplicate row checking
- Date format conversion
- Feature engineering
- Outlier detection using boxplot
- Saving cleaned dataset

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

## Generated Outputs
- Cleaned Dataset
- Statistical Summary Report
- Boxplot Visualization
- Data Dictionary

## Project Structure

ApexPlanet-Task1-Data-Wrangling
│
├── data
├── notebooks
├── scripts
├── reports
├── screenshots
└── README.md
"""

# Save README.md
with open("../README.md", "w", encoding="utf-8") as file:
    file.write(readme_content)

print("README File Created Successfully!")


# =========================================================
# PROJECT COMPLETED
# =========================================================

print("\n========================================")
print("TASK 1 COMPLETED SUCCESSFULLY")
print("========================================")