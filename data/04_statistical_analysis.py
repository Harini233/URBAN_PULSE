
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv(
    Path(__file__).resolve().with_name("cleaned_data.csv"),
    low_memory=False,
    dtype={"facility_type": "string"}
)

# Select valid resolution durations
# Exclude missing and negative values
resolution = df.loc[
    df["resolution_hours"].notna() &
    (df["resolution_hours"] >= 0),
    "resolution_hours"
]

print("VALID RESOLUTION RECORDS:", len(resolution))

# 1. CENTRAL TENDENCY
print("\nCENTRAL TENDENCY")

print("Mean:", resolution.mean())
print("Median:", resolution.median())
print("Mode:", resolution.mode().iloc[0])

# 2. SPREAD
print("\nSPREAD")

print("Minimum:", resolution.min())
print("Maximum:", resolution.max())
print("Range:", resolution.max() - resolution.min())
print("Variance:", resolution.var())
print("Standard deviation:", resolution.std())

# 3. QUARTILES AND IQR
Q1 = resolution.quantile(0.25)
Q2 = resolution.quantile(0.50)
Q3 = resolution.quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print("\nOUTLIER ANALYSIS")

print("Q1:", Q1)
print("Q2:", Q2)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower bound:", lower_bound)
print("Upper bound:", upper_bound)

outliers = resolution[
    (resolution < lower_bound) |
    (resolution > upper_bound)
]

print("Number of outliers:", len(outliers))

outlier_percentage = (len(outliers) / len(resolution)) * 100

print("Outlier percentage:", outlier_percentage)

# 4. SKEWNESS
print("\nSKEWNESS")

print("Skewness:", resolution.skew())

# 5. HISTOGRAM
plt.figure(figsize=(10, 5))

sns.histplot(
    resolution,
    bins=50,
    kde=True
)

plt.title("Distribution of Complaint Resolution Time")
plt.xlabel("Resolution Hours")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 6. BOXPLOT
plt.figure(figsize=(10, 4))

sns.boxplot(x=resolution)

plt.title("Resolution Time Outlier Analysis")
plt.xlabel("Resolution Hours")
plt.tight_layout()
plt.show()
