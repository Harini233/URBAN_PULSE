
import requests
import pandas as pd

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

# Load our existing 5,000 records
df_existing = pd.read_csv("data/raw_data.csv")

all_data = [df_existing]

limit = 10000
total_records = 100000

for offset in range(5000, total_records, limit):

    params = {
        "$limit": limit,
        "$offset": offset,
        "$order": "created_date DESC"
    }

    response = requests.get(url, params=params, timeout=120)
    response.raise_for_status()

    batch = response.json()

    if not batch:
        break

    batch_df = pd.DataFrame(batch)
    all_data.append(batch_df)

    print(f"Fetched: {sum(len(x) for x in all_data)}")

# Combine all batches
final_df = pd.concat(all_data, ignore_index=True)

# Remove duplicate request IDs
final_df = final_df.drop_duplicates(
    subset="unique_key"
)

final_df.to_csv("data/raw_data_100k.csv", index=False)

print("Final shape:", final_df.shape)
print("Extraction completed!")
