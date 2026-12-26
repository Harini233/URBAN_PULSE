# Statistical Analysis and Key Findings

## 1. Overview

Statistical analysis was performed on the NYC 311 service request dataset to understand complaint patterns, resolution duration and potential delays.

Python libraries such as Pandas and NumPy were used for numerical analysis and data interpretation.

## 2. Resolution Time Analysis

Resolution duration was calculated in hours using the request creation and closure timestamps.

| Statistical Measure | Result |
|---|---:|
| Valid resolution records | 72,612 |
| Mean resolution time | 21.75 hours |
| Median resolution time | 3.08 hours |
| Minimum | 0 hours |
| Maximum | 220.96 hours |
| Standard deviation | 36.88 hours |
| First Quartile (Q1) | 0.83 hours |
| Third Quartile (Q3) | 25.05 hours |

The mean is considerably higher than the median, suggesting that some requests take much longer to resolve than others.

## 3. Resolution Time Distribution

The resolution-time distribution was positively skewed, with a skewness value of approximately 2.15.

Approximately 49.6% of valid resolution records were resolved within three hours.

A smaller group of requests had substantially longer resolution durations.

## 4. Outlier Analysis

The Interquartile Range (IQR) method was used to identify potential outliers.

- Q1: 0.83 hours
- Q3: 25.05 hours
- IQR: 24.22 hours
- Upper outlier boundary: 61.38 hours
- Potential upper outliers: 9,952 records

These records were treated as potential outliers for investigation, not automatically removed from the analysis.

## 5. Key Findings

### Complaint Categories
- Illegal Parking was the most frequently reported category, with 18,107 requests.
- Heat/Hot Water recorded 13,732 requests.
- Noise – Residential recorded 9,532 requests.

### Agency Workload
- NYPD handled 42,397 requests.
- HPD handled 31,735 requests.
- Together, these agencies accounted for approximately 70.6% of all recorded requests.

### Borough Distribution
- Brooklyn recorded the highest complaint volume with 33,300 requests.
- Queens followed with 23,632 requests.
- Staten Island recorded 3,300 requests.

### Time-Based Patterns
- Thursday recorded the highest request volume with 23,276 requests.
- Friday followed with 22,313 requests.
- The 2 PM hour recorded the highest hourly volume with 6,335 requests.

### Recorded Closure Status
- 70,312 requests were recorded as Closed.
- The recorded closure share was 66.96%.
- 3,457 requests were recorded as Open.

### Resolution Performance
- Heat/Hot Water had a median resolution time of 69.06 hours across 8,485 valid resolution records.
- Unsanitary Condition had a median resolution time of 88.41 hours.
- Sidewalk Condition had a median resolution time of 95.54 hours, based on 300 valid resolution records.

### Geographic Data Quality
- 103,463 records had valid geographical coordinates.
- 1,537 records had missing coordinates.

## 6. High-Volume and Longer-Resolution Categories

Heat/Hot Water stands out because it combines substantial complaint volume with a relatively long median resolution time.

Unsanitary Condition also showed a longer median resolution time, while Sidewalk Condition had a particularly high median based on a smaller number of valid resolution records.

## 7. Interpretation

The analysis indicates that complaint volume and resolution duration vary considerably across categories, agencies and boroughs.

High request volume does not necessarily indicate poor service performance. Differences in complaint complexity, agency responsibilities and data completeness should be considered when interpreting the results.