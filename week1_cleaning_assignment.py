# Week 1 Assignment: Cleaning Data
# ------------------------------------- #
# 1. Cleaning the messy employees data
import pandas as pd
# Read in the messy employees data
df = pd.read_csv("employees_messy.csv", index_col="employee_id")
# Before cleaning, print the original DataFrame
print("Original DataFrame:")
print(df.to_string())
# Before cleaning, print the DataFrame info to see the data types and missing values
print("\nDataFrame Info:")
print(df.info())
# Clean the data by sorting the index, filling missing values, and standardizing department names
df = df.sort_index()
df = df.astype(object).fillna("Pending Verification")
# Standardize department names
df["department"] = df["department"].replace({"ENGINEERING": "Engineering", "engineering": "Engineering", "DATA": "Data", "data": "Data", "sales": "Sales", "marketing": "Marketing", " Marketing ": "Marketing"})
df["department"] = df["department"].astype(str).str.strip()
# Standardize name formatting by stripping whitespace
df["name"] = df["name"].astype(str).str.strip()
# Standardize remote work status
df["remote"] = df["remote"].replace({"N": "No", "Y": "Yes"})
# After cleaning, print the unique department names to verify standardization
print(df["department"].unique())
# Check for duplicate rows and print the count before cleaning
print("Duplicate rows before:", df.duplicated().sum())
# Remove duplicate rows
df = df.drop_duplicates()
# Check for duplicate rows and print the count after cleaning
print("Duplicate rows after:", df.duplicated().sum())
# Clean the join_date column by converting to datetime and formatting
df["join_date"] = pd.to_datetime(df["join_date"], format="mixed", errors="coerce").dt.strftime("%Y-%m-%d").fillna("Pending Verification")
# Remove both "$" and "," (plus any extra spaces) from salary_usd
df["salary_usd"] = (
    df["salary_usd"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
for col in df.columns:
    # Try converting the column to numbers; turn text like "Pending Verification" into NaN
    numeric_col = pd.to_numeric(df[col], errors="coerce")
    # Only print min/max if the column actually contains numbers
    if numeric_col.notna().any():
        print(f"{col}: Min = {numeric_col.min()}, Max = {numeric_col.max()}")
# 1. Convert age temporarily to numbers ("Pending Verification" becomes NaN)
age_nums = pd.to_numeric(df["age"], errors="coerce")
# 2. Create a condition for invalid ages (less than 18 OR greater than 70)
invalid_age = (age_nums < 18) | (age_nums > 70)
# 3. Preview the bad rows first
print("Unrealistic age rows:")
print(df[invalid_age])
# 4. Replace unrealistic ages with "Pending Verification"
df.loc[invalid_age, "age"] = "Pending Verification"
# 5. Re-check min and max for age
clean_age = pd.to_numeric(df["age"], errors="coerce")
print(f"\nCleaned age -> Min = {clean_age.min()}, Max = {clean_age.max()}")
# After cleaning, print the cleaned DataFrame and its info
print("Cleaned DataFrame:")
print(df.to_string())
print("\nCleaned DataFrame Info:")
print(df.info())
df.to_csv("employee_cleaned.csv")
