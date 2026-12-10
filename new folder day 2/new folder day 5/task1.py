import pandas as pd

# Read CSV file
df = pd.read_csv("customers.csv")

# Before cleaning summary
print("BEFORE CLEANING")
print("Rows and Columns:", df.shape)
print("Missing Values:")
print(df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())

# Requirement 1: Handle Missing Values
for col in df.columns:
    if df[col].isnull().any():
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna("Unknown")

print("\nMissing Values Handled")

# Requirement 2: Fix Data Types
for col in df.columns:
    if df[col].dtype == "object":
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() == df[col].notna().sum():
            df[col] = converted

print("Data Types Fixed")
print(df.dtypes)

# Requirement 3: Remove Duplicates and Standardise Text
df = df.drop_duplicates()

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip().str.title()

print("Duplicates Removed and Text Standardised")

# Requirement 4: Detect Outliers using IQR
print("\nOUTLIERS DETECTION")

numeric_cols = df.select_dtypes(include="number").columns

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]

    print(col, "Outliers:", len(outliers))

# Requirement 5: Before/After Summary and Save
print("\nAFTER CLEANING")
print("Rows and Columns:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())

df.to_csv("clean_data.csv", index=False)

print("\nCleaned data saved successfully!")
