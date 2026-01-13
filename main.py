import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load subset for performance
df = pd.read_csv("online_retail.csv")

# Your code starts here

# Calculate revenue for each row
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Group by Country and sum the revenue
revenue_by_country = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False)

# Display the total revenue per country
print(revenue_by_country)

# Text-based representation of data values for the plot
print("\nRevenue by Country (GBP):")
print(revenue_by_country.to_dict())

# Plot total revenue by country
plt.figure(figsize=(12, 6))
sns.barplot(x=revenue_by_country.index, y=revenue_by_country.values, palette="viridis")
plt.xticks(rotation=90)
plt.ylabel("Revenue (GBP)")
plt.title("Total Revenue by Country")
plt.tight_layout()
plt.show()