import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Find the input CSV file
base_folder = Path(__file__).resolve().parent

possible_files = [
    "clean_data.csv",
    "merged_data.csv",
    "cleaned_orders.csv",
    "orders.csv",
    "customers.csv",
    "customer.csv"
]

csv_file = None

for folder in [base_folder, *base_folder.parents]:
    for filename in possible_files:
        file_path = folder / filename
        if file_path.exists():
            csv_file = file_path
            break
    if csv_file:
        break

if csv_file is None:
    raise FileNotFoundError(
        "CSV file not found. Please check your CSV files."
    )

df = pd.read_csv(csv_file)

print("Data loaded successfully!")
print(df.head())

# Create output folder
output_folder = base_folder / "reports" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

# Select columns
numeric_cols = df.select_dtypes(include="number").columns.tolist()

categorical_cols = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

if not numeric_cols:
    raise ValueError("No numeric columns found in CSV file.")

value_col = numeric_cols[0]

# 1. Bar Chart
plt.figure(figsize=(8, 5))

if categorical_cols:
    category_col = categorical_cols[0]
    df[category_col].value_counts().head(10).plot(
        kind="bar"
    )
    plt.xlabel(category_col)
    plt.ylabel("Count")
    insight = f"Top categories in {category_col} are displayed."
else:
    df[value_col].head(10).plot(kind="bar")
    plt.xlabel("Records")
    plt.ylabel(value_col)
    insight = f"First 10 values of {value_col} are displayed."

plt.title("Bar Chart")
plt.text(0.5, -0.25, insight, ha="center",
         transform=plt.gca().transAxes)
plt.tight_layout()
plt.savefig(output_folder / "bar_chart.png")
plt.close()


# 2. Histogram
plt.figure(figsize=(8, 5))

df[value_col].dropna().plot(kind="hist", bins=20)

plt.title("Histogram")
plt.xlabel(value_col)
plt.ylabel("Frequency")
plt.text(0.5, -0.25,
         f"Distribution of {value_col} is shown.",
         ha="center", transform=plt.gca().transAxes)
plt.tight_layout()
plt.savefig(output_folder / "histogram.png")
plt.close()


# 3. Scatter Plot
plt.figure(figsize=(8, 5))

if len(numeric_cols) >= 2:
    x_col = numeric_cols[0]
    y_col = numeric_cols[1]
    plt.scatter(df[x_col], df[y_col])
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    insight = f"Relationship between {x_col} and {y_col}."
else:
    plt.scatter(df.index, df[value_col])
    plt.xlabel("Records")
    plt.ylabel(value_col)
    insight = f"Values of {value_col} across records."

plt.title("Scatter Plot")
plt.text(0.5, -0.25, insight, ha="center",
         transform=plt.gca().transAxes)
plt.tight_layout()
plt.savefig(output_folder / "scatter_plot.png")
plt.close()


# 4. Line Chart
plt.figure(figsize=(8, 5))

df[value_col].reset_index(drop=True).plot(kind="line")

plt.title("Line Chart")
plt.xlabel("Records")
plt.ylabel(value_col)
plt.text(0.5, -0.25,
         f"Trend of {value_col} across records.",
         ha="center", transform=plt.gca().transAxes)
plt.tight_layout()
plt.savefig(output_folder / "line_chart.png")
plt.close()


# 5. Box Plot
plt.figure(figsize=(8, 5))

df[value_col].dropna().plot(kind="box")

plt.title("Box Plot")
plt.ylabel(value_col)
plt.text(0.5, -0.25,
         f"Spread and outliers of {value_col}.",
         ha="center", transform=plt.gca().transAxes)
plt.tight_layout()
plt.savefig(output_folder / "box_plot.png")
plt.close()


print("\nAll 5 charts created successfully!")
print("Output folder:", output_folder)
