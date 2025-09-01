import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the encoded data
df_encoded = pd.read_csv("dataset/sales_data_encoded.csv", parse_dates=["Date"])

# List of categorical columns that were encoded
categorical_cols = ["Store ID", "Product ID", "Category", "Region", "Weather Condition", "Seasonality"]
categorical_numeric = [col + '_numeric' for col in categorical_cols]

# List of key metrics
key_metrics = ['Inventory Level', 'Units Sold', 'Units Ordered', 'Price', 'Discount', 'Demand']

# Create a figure for the heatmap
plt.figure(figsize=(16, 14))

# Create a correlation matrix for the encoded columns and key metrics
corr_matrix = df_encoded[categorical_numeric + key_metrics].corr()

# Create a mask to hide the upper triangle
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))

# Plot the heatmap with the mask
sns.heatmap(corr_matrix, mask=mask, annot=True, cmap='viridis', fmt='.2f', 
            linewidths=0.5, cbar_kws={"shrink": .8}, annot_kws={"size": 10})

plt.title('Correlation Heatmap of Encoded Categorical Variables and Key Metrics', fontsize=16)
plt.tight_layout()
plt.savefig('encoded_variables_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

# Create a second heatmap focusing only on correlations between categorical variables and key metrics
plt.figure(figsize=(14, 10))

# Extract the relevant portion of the correlation matrix
focused_corr = corr_matrix.loc[categorical_numeric, key_metrics]

# Plot the focused heatmap
sns.heatmap(focused_corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, annot_kws={"size": 12})
plt.title('Correlation Between Categorical Variables and Key Metrics', fontsize=16)
plt.tight_layout()
plt.savefig('categorical_metrics_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

# Print the correlation values for reference
print("\nCorrelation between encoded categorical variables and key metrics:")
print(focused_corr)