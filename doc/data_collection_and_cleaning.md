# Data Collection and Cleaning

## 1. Data Collection

The NYC 311 Service Requests dataset was used for this project to analyze public service complaints reported across New York City.

The data was retrieved from the NYC Open Data platform using Python.

### Dataset Details

| Attribute | Details |
|---|---|
| Dataset | NYC 311 Service Requests |
| Records collected | 105,000 |
| Data coverage | December 2026 |
| Geographical scope | New York City |
| Storage format | CSV |
| Database | MySQL |

## 2. Data Inspection

After extracting the dataset, an initial inspection was performed using Pandas to understand its structure and quality.

The inspection included:
- Checking the number of rows and columns.
- Identifying column names and data types.
- Checking missing values.
- Identifying duplicate records.
- Reviewing date and time fields.
- Examining complaint categories and borough values.

## 3. Data Cleaning

The following preprocessing activities were performed:

- Removed duplicate records using the unique request identifier.
- Converted date columns into appropriate datetime formats.
- Handled missing values in relevant fields.
- Standardized and reviewed categorical values.
- Validated geographical coordinates.
- Checked resolution duration values for invalid or negative values.

## 4. Feature Engineering

Additional analytical columns were created to support the investigation.

| Feature | Purpose |
|---|---|
| `resolution_hours` | Measures the time taken to resolve a request. |
| `is_closed` | Identifies requests recorded with a Closed status. |
| `created_year` | Extracts the year of request creation. |
| `created_month` | Extracts the month of request creation. |
| `created_weekday` | Identifies the weekday of request creation. |
| `created_hour` | Extracts the hour of request creation. |

## 5. Data Quality Summary

| Quality Check | Result |
|---|---:|
| Total records | 105,000 |
| Duplicate records | 0 |
| Valid geographical coordinates | 103,463 |
| Records with missing coordinates | 1,537 |

## 6. Output

The cleaned dataset was prepared for storage in MySQL and subsequent SQL and statistical analysis.