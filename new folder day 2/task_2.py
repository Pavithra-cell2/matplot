# Conda is useful for Data Science and Machine Learning projects.
# It can manage both Python packages and non-Python dependencies.
# It also supports managing different Python versions and environments.
import pandas as pd

# Read CSV files
customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")

print("TASK 2 - EXPLORATORY DATA ANALYSIS")

# Requirement 1: Summary Statistics
print("\n1. SUMMARY STATISTICS")

numeric_cols = customers.select_dtypes(include="number").columns.tolist()

if numeric_cols:
    print(customers[numeric_cols].describe().loc[
        ["mean", "50%", "min", "max", "std"]
    ])
else:
    print("No numeric columns found in customers.csv")

# Requirement 2: GroupBy Analysis
print("\n2. GROUPBY ANALYSIS")

merged_preview = pd.merge(
    customers, orders,
    on="customer_id",
    how="inner"
)

group_cols = merged_preview.select_dtypes(
    include="object"
).columns.tolist()

analysis_cols = [
    col for col in merged_preview.select_dtypes(include="number").columns
    if col != "customer_id" and "id" not in col.lower()
]

if group_cols and analysis_cols:
    result = merged_preview.groupby(group_cols[0])[analysis_cols].agg(
        ["mean", "sum", "count"]
    )
    print(result)
else:
    print("No suitable columns found for groupby analysis")

# Requirement 3: Correlation
print("\n3. TOP 3 CORRELATION RELATIONSHIPS")

corr_cols = [
    col for col in merged_preview.select_dtypes(include="number").columns
    if col != "customer_id" and "id" not in col.lower()
]

if len(corr_cols) >= 2:
    corr = merged_preview[corr_cols].corr()

    pairs = corr.where(
        ~pd.DataFrame(
            [[i == j for j in range(len(corr_cols))]
             for i in range(len(corr_cols))],
            index=corr.index,
            columns=corr.columns
        )
    ).stack().reset_index()

    pairs.columns = ["Column 1", "Column 2", "Correlation"]

    pairs["Pair"] = pairs.apply(
        lambda x: tuple(sorted([x["Column 1"], x["Column 2"]])),
        axis=1
    )

    pairs = pairs.drop_duplicates("Pair")
    print(pairs.reindex(
        pairs["Correlation"].abs().sort_values(
            ascending=False
        ).index
    ).head(3)[["Column 1", "Column 2", "Correlation"]])
else:
    print("Need at least two numeric columns for correlation")

# Requirement 4: Business Questions
print("\n4. BUSINESS QUESTIONS AND ANSWERS")

if analysis_cols:
    col = analysis_cols[0]

    print("Q1: What is the average", col, "?")
    print("Answer:", merged_preview[col].mean())

    print("\nQ2: What is the maximum", col, "?")
    print("Answer:", merged_preview[col].max())

    print("\nQ3: What is the minimum", col, "?")
    print("Answer:", merged_preview[col].min())
else:
    print("No suitable numeric column for business questions")

# Requirement 5: Merge Two Tables
print("\n5. MERGING CUSTOMERS AND ORDERS")

final_data = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="inner"
)

print(final_data.head())
print("\nMerged Rows and Columns:", final_data.shape)

final_data.to_csv("merged_data.csv", index=False)

print("\nMerged data saved successfully!")
