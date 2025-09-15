
# import libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# load dataset
df=pd.read_csv(r"C:\Users\admin\Downloads\archive (1)\AB_NYC_2019.csv", low_memory=False)

# Explore dataset
print(df.shape)
print(df.head(5))
print(df.head())
print(df.info())
print(df.isnull().sum())

# statistics
print(df.describe)

# Handling missing data
df_dropna = df.dropna()
print(df_dropna.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()
print(df.duplicated().sum())
print(df.shape)

# Standarization
# convert all column names to lowercase

df.columns = df.columns.str.lower()



for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].str.strip()

if 'name' in df.columns:
    df['name'] = df['name'].str.title()

print("columns standarized successfully")


# outlier detection(with the use of numpy)
plt.figure(figsize=(6,4))
sns.boxplot(x=df['price'])
plt.show()

from scipy import stats
z = np.abs(stats.zscore(df['price']))
df = df[(z < 3)]

#Verify cleaned data
print(df.shape)
print(df.isnull().sum())
print(df.duplicated().sum())

#Saved cleaned data
df.to_csv("cleaned_dataset1.csv", index=False)
print("Cleaned dataset saved successfully!")