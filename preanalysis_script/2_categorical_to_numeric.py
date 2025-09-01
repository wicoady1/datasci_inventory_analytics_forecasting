import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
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

# Create a correlation matrix for the encoded columns
corr_columns = [col + '_numeric' for col in categorical_cols] + ['Inventory Level', 'Units Sold', 'Units Ordered', 'Price', 'Discount', 'Demand']
corr_matrix = df_encoded[corr_columns].corr()

# Plot the full heatmap
plt.figure(figsize=(18, 16))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, annot_kws={"size": 10})
plt.title('Full Correlation Heatmap with Encoded Categorical Variables', fontsize=16)
plt.tight_layout()
plt.savefig('full_correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

print('\nCorrelation Matrix:')
print(corr_matrix)

# Create a focused heatmap showing only correlations between categorical variables and key metrics
key_metrics = ['Inventory Level', 'Units Sold', 'Units Ordered', 'Price', 'Discount', 'Demand']
categorical_numeric = [col + '_numeric' for col in categorical_cols]

# Extract the relevant portion of the correlation matrix
focused_corr = corr_matrix.loc[categorical_numeric, key_metrics]

# Plot the focused heatmap
plt.figure(figsize=(14, 12))
sns.heatmap(focused_corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, annot_kws={"size": 12})
plt.title('Correlation Between Categorical Variables and Key Metrics', fontsize=16)
plt.tight_layout()
plt.savefig('categorical_key_metrics_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

# Save the encoded dataframe to a new CSV file
df_encoded.to_csv("dataset/sales_data_encoded.csv", index=False)
print("\nEncoded data saved to 'dataset/sales_data_encoded.csv'")