import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Load the data
df = pd.read_csv("dataset/sales_data.csv", parse_dates=["Date"])

# Create a copy of the dataframe to avoid modifying the original
df_encoded = df.copy()

# List of categorical columns to encode
categorical_cols = ["Store ID", "Product ID", "Category", "Region", "Weather Condition", "Seasonality"]

# Create a dictionary to store the mapping for each column
mapping_dict = {}

# Apply label encoding to each categorical column
for col in categorical_cols:
    # Create a label encoder for each column
    le = LabelEncoder()
    # Fit and transform the column
    df_encoded[col + '_numeric'] = le.fit_transform(df[col])
    # Store the mapping for reference
    mapping_dict[col] = dict(zip(le.classes_, range(len(le.classes_))))

# Print the mapping for each column
for col, mapping in mapping_dict.items():
    print(f"\n{col} mapping:")
    for category, numeric in mapping.items():
        print(f"  {category} -> {numeric}")

# Set up the figure for multiple plots
plt.figure(figsize=(20, 15))

# 1. Create a correlation heatmap for categorical variables vs key metrics
key_metrics = ['Inventory Level', 'Units Sold', 'Units Ordered', 'Price', 'Discount', 'Demand']
categorical_numeric = [col + '_numeric' for col in categorical_cols]

# Calculate correlation matrix
corr_matrix = df_encoded[categorical_numeric + key_metrics].corr()

# Extract the relevant portion of the correlation matrix
focused_corr = corr_matrix.loc[categorical_numeric, key_metrics]

# Plot the focused heatmap
plt.subplot(2, 2, 1)
sns.heatmap(focused_corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title('Correlation Between Categorical Variables and Key Metrics', fontsize=14)
plt.tight_layout()

# 2. Create boxplots for demand by category
plt.subplot(2, 2, 2)
sns.boxplot(x='Category', y='Demand', data=df)
plt.title('Demand Distribution by Category', fontsize=14)
plt.xticks(rotation=45)
plt.tight_layout()

# 3. Create boxplots for demand by region
plt.subplot(2, 2, 3)
sns.boxplot(x='Region', y='Demand', data=df)
plt.title('Demand Distribution by Region', fontsize=14)
plt.tight_layout()

# 4. Create boxplots for demand by weather condition
plt.subplot(2, 2, 4)
sns.boxplot(x='Weather Condition', y='Demand', data=df)
plt.title('Demand Distribution by Weather Condition', fontsize=14)
plt.xticks(rotation=45)
plt.tight_layout()

# Save the figure
plt.savefig('categorical_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

# Additional analysis: Average metrics by categorical variables
print("\n===== Average Metrics by Category =====")
print(df.groupby('Category')[key_metrics].mean())

print("\n===== Average Metrics by Region =====")
print(df.groupby('Region')[key_metrics].mean())

print("\n===== Average Metrics by Weather Condition =====")
print(df.groupby('Weather Condition')[key_metrics].mean())

print("\n===== Average Metrics by Seasonality =====")
print(df.groupby('Seasonality')[key_metrics].mean())

# Save the encoded dataframe to a new CSV file
df_encoded.to_csv("dataset/sales_data_encoded.csv", index=False)
print("\nEncoded data saved to 'dataset/sales_data_encoded.csv'")