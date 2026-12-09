import pandas as pd

# Step 1: Create orders.csv file
data = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900
"""

with open("orders.csv", "w") as file:
    file.write(data)

# Step 2: Load CSV file
df = pd.read_csv("orders.csv")

print("Original Data:")
print(df)

# Step 3: Find missing values
print("\nMissing Values:")
print(df.isna().sum())

# Step 4: Find duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Step 5: Remove duplicate rows
df = df.drop_duplicates()

# Step 6: Fill missing amount with median
median_value = df["amount"].median()

df["amount"] = df["amount"].fillna(median_value)

print("\nMedian used:", median_value)

# Step 7: Change data types
df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)

# Step 8: GroupBy and Aggregation
result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)

# Step 9: Print final output
print("\nFinal Result:")
print(result)
