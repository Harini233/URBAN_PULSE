
import pandas as pd

df = pd.read_csv("data/raw_data_100k.csv")

# 1. Dataset dimensions
print("Dataset shape:", df.shape)

# 2. Column information
print("\nColumn information:")
print(df.info())

# 3. First five records
print("\nSample records:")
print(df.head())

# 4. Missing values
print("\nMissing values:")
print(df.isnull().sum().sort_values(ascending=False))

# 5. Duplicate request IDs
print("\nDuplicate IDs:", df["unique_key"].duplicated().sum())

# 6. Unique complaint categories
print("\nComplaint categories:", df["complaint_type"].nunique())

# 7. Borough distribution
print("\nBorough distribution:")
print(df["borough"].value_counts())
