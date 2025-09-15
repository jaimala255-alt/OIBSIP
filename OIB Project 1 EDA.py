import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load sales dataset
df = pd.read_csv(r"C:\Users\admin\Downloads\archive (10)\retail_sales_dataset.csv")

# Convert Date to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Create Total_Sales column
df['Total_Sales'] = df['Quantity'] * df['Price per Unit']

# Drop duplicates
df.drop_duplicates(inplace=True)

print(df.head())

#Descriptive statistics
print(df.describe())

print("Mean:", df['Total_Sales'].mean())
print("Median:", df['Total_Sales'].median())
print("Mode:", df['Total_Sales'].mode()[0])
print("Standard Deviation:", df['Total_Sales'].std())

# Time series analysis
# Monthly sales trend
monthly_sales = df.groupby(df['Date'].dt.to_period("M"))['Total_Sales'].sum()

monthly_sales.plot(kind='line', marker='o', figsize=(10,5))
plt.title("Monthly Sales Trend")
plt.ylabel("Revenue")
plt.show()

#Product analysis
# Top 5 products by revenue
top_products = df.groupby('Product Category')['Total_Sales'].sum().sort_values(ascending=False).head()
print(top_products)

top_products.plot(kind='bar', title="Top 5 Products by Revenue", figsize=(8,4))
plt.ylabel("Revenue")
plt.show()

#Visualization(Heatmap)
sns.heatmap(df[['Quantity','Price per Unit','Total_Sales']].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()