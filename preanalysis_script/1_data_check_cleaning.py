import pandas as pd

df = pd.read_csv("dataset/sales_data.csv", parse_dates=["Date"])

# Check shape and columns
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())

# Basic info
print("\nInfo:")
print(df.info())

# Quick look
df.head()

# Missing values count
df.isnull().sum()

# Summary statistics for numeric columns
df.describe().T

categorical_cols = ["Store ID", "Product ID", "Category", "Seasonality", "Region", "Weather Condition", "Epidemic"]
for col in categorical_cols:
    print(f"\n{col} unique values: {df[col].nunique()}")
    print(df[col].unique()[:10])  # show first 10 unique values

print("Date range:", df["Date"].min(), "to", df["Date"].max())
