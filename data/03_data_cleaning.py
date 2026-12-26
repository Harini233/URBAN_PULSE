
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv(
    "data/raw_data_100k.csv",
    low_memory=False,
    dtype={"facility_type": "string"}
)

print("Original shape:", df.shape)

# 1. Remove duplicate request IDs
df = df.drop_duplicates(subset="unique_key")

# 2. Clean text columns
text_columns = df.select_dtypes(include=["object", "string"]).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# 3. Convert date columns
date_columns = [
    "created_date",
    "closed_date",
    "due_date",
    "resolution_action_updated_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        errors="coerce",
        utc=True
    )

# 4. Convert coordinates to numeric
df["latitude"] = pd.to_numeric(
    df["latitude"], errors="coerce"
)

df["longitude"] = pd.to_numeric(
    df["longitude"], errors="coerce"
)

# Flag invalid coordinates
df["invalid_coordinates"] = (
    ~df["latitude"].between(-90, 90)
    | ~df["longitude"].between(-180, 180)
)

# 5. Create derived columns

# Closure indicator
df["is_closed"] = df["closed_date"].notna()

# Calculate resolution duration in hours
df["resolution_hours"] = (
    df["closed_date"] - df["created_date"]
).dt.total_seconds() / 3600

# Flag invalid resolution durations
df["invalid_resolution"] = (
    df["resolution_hours"].notna()
    & (df["resolution_hours"] < 0)
)

# Preserve invalid durations as missing
df.loc[
    df["invalid_resolution"],
    "resolution_hours"
] = np.nan

# Temporal features
df["created_year"] = df["created_date"].dt.year
df["created_month"] = df["created_date"].dt.month
df["created_weekday"] = df["created_date"].dt.day_name()
df["created_hour"] = df["created_date"].dt.hour

# Save cleaned dataset
df.to_csv("data/cleaned_data.csv", index=False)

print("\nCleaning completed!")
print("Cleaned shape:", df.shape)
print("\nMissing values after cleaning:")
print(df.isnull().sum().sort_values(ascending=False).head(10))

print("\nResolution statistics:")
print(df["resolution_hours"].describe())


print("\nVALIDATION RESULTS")

print("Closed date records:", df["closed_date"].notna().sum())

print("Invalid resolution durations:",
      df["invalid_resolution"].sum())

print("Valid resolution durations:",
      df["resolution_hours"].notna().sum())

print("Invalid coordinates:",
      df["invalid_coordinates"].sum())

print("Duplicate IDs:",
      df["unique_key"].duplicated().sum())