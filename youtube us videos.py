import pandas as pd

df = pd.read_csv(r"C:\Users\admin\Downloads\archive (12)\USvideos.csv")

print(df.shape)
print(df.head())

print(df.columns)
print(df.info())
print(df.describe(include="all"))

print(df.isnull().sum())

df['decription'] = df['description'].fillna("No description")
df['tags'] = df['tags'].fillna("No tags")

print(df['description'].fillna("No description"))
print( df['tags'].fillna("No tags"))

print(df.drop_duplicates())
print(df.drop_duplicates(subset=['video_id']))

# Convert trending_date into datetime
df['trending_date'] = pd.to_datetime(df['trending_date'], errors='coerce')

# Convert publish_time into datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Lowercase category for consistency (if text-based)
df['channel_title'] = df['channel_title'].str.lower().str.strip()

import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import numpy as np

# Boxplot for views
plt.figure(figsize=(6,4))
sns.boxplot(x=df['views'])
plt.title("Outliers in Views")
plt.show()

# Z-score method to remove extreme outliers in views
z = np.abs(stats.zscore(df['views']))
df = df[z < 3]

print("Shape after cleaning:", df.shape)
print(df.isnull().sum())


df.to_csv("cleaned_youtube_trending.csv", index=False)
print("Cleaned dataset saved!")