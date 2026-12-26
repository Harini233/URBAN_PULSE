# Database Design and SQL Analysis

## 1. Database Overview

MySQL was used to store the cleaned NYC 311 service request dataset and perform structured analytical queries.

**Database Name:** `urban_pulse`

**Table Name:** `complaints`

## 2. Data Loading

The cleaned dataset was loaded into MySQL using Python and the MySQL connector.

The loading process involved:
- Establishing a connection to MySQL.
- Creating and preparing the database table.
- Loading the cleaned records.
- Validating the number of records stored.

**Total records loaded:** 105,000

## 3. SQL Analytical Investigations

SQL queries were developed to investigate the following areas:

| No. | Analysis | Purpose |
|---:|---|---|
| 1 | Total Request Volume | Calculate the total number of unique requests. |
| 2 | Top Complaint Categories | Identify the most frequently reported complaints. |
| 3 | Agency Workload | Analyze the distribution of requests across agencies. |
| 4 | Borough Distribution | Compare complaint volume across boroughs. |
| 5 | Monthly Trend | Examine request volume by month. |
| 6 | Weekday and Hourly Demand | Identify when requests are most frequently created. |
| 7 | Status Distribution | Analyze the distribution of request statuses. |
| 8 | Resolution Statistics | Calculate descriptive statistics for resolution duration. |
| 9 | Resolution by Category | Compare median resolution time across complaint categories. |
| 10 | Resolution by Agency | Compare median resolution time across agencies. |
| 11 | Outlier Detection | Apply the IQR method to identify potential resolution-time outliers. |
| 12 | Resolution Distribution | Examine resolution-time distribution and skewness. |
| 13 | Geographic Analysis | Examine complaint concentration using boroughs and coordinates. |
| 14 | Closure Rate by Borough | Compare recorded closure percentages across boroughs. |
| 15 | High-Volume and Long-Resolution Categories | Identify categories with substantial request volume and longer median resolution times. |

## 4. SQL Techniques Used

The investigations used SQL concepts including:

- `SELECT`, `WHERE`, `GROUP BY` and `ORDER BY`
- Aggregate functions such as `COUNT()`, `AVG()`, `MIN()` and `MAX()`
- `COUNT(DISTINCT)` for unique request counts
- Common Table Expressions (CTEs)
- Window functions such as `ROW_NUMBER()`
- Conditional aggregation using `CASE`
- Median calculations using ranked records

## 5. Database Validation

The loaded data was validated by comparing the total record count in MySQL with the cleaned dataset.

- Expected records: 105,000
- Records stored: 105,000
- Duplicate unique request identifiers: 0

## 6. Output

The SQL analysis produced structured results that were used for further statistical analysis and dashboard visualizations.