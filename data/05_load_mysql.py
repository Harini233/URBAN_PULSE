
import os
from pathlib import Path

import pandas as pd
from sqlalchemy import URL, create_engine

# 1. Read cleaned CSV
df = pd.read_csv(
    Path(__file__).resolve().with_name("cleaned_data.csv"),
    low_memory=False
)

# 2. Select columns matching our MySQL table
columns = [
    "unique_key",
    "created_date",
    "closed_date",
    "agency",
    "complaint_type",
    "borough",
    "status",
    "latitude",
    "longitude",
    "resolution_hours",
    "is_closed",
    "created_year",
    "created_month",
    "created_weekday",
    "created_hour"
]

df = df[columns].copy()

# 3. Convert missing values to None
df = df.astype(object).where(pd.notna(df), None)

# 4. Connect to MySQL
password = os.environ["MYSQL_PASSWORD"]

engine = create_engine(
    URL.create(
        "mysql+pymysql",
        username="root",
        password=password,
        host="localhost",
        port=3306,
        database="urban_pulse",
    )
)

# 5. Load data
df.to_sql(
    name="complaints",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=1000
)

print("Data loaded successfully!")
print("Total records:", len(df))
