# Dashboard Documentation

## 1. Overview

An interactive dashboard named **Urban Pulse** was developed using Streamlit to present the findings from the NYC 311 service request analysis.

The dashboard provides a visual overview of complaint categories, geographical distribution, agency workload, request timing and resolution performance.

## 2. Technologies Used

- Streamlit – Dashboard development
- Plotly – Interactive charts
- Pandas – Data processing
- MySQL – Data retrieval and storage
- Python – Backend analysis and application logic

## 3. Key Performance Indicators (KPIs)

The dashboard displays five key metrics:

| KPI | Value | Description |
|---|---:|---|
| Total Requests | 105,000 | Total service requests analyzed |
| Recorded Closure | 66.96% | Percentage of requests recorded as Closed |
| Open Requests | 3,457 | Requests with Open status |
| Median Resolution | 3.08 hours | Median valid resolution duration |
| Above 72 Hours | 10.97% | Share of valid resolution records exceeding 72 hours |

## 4. Dashboard Sections

### Complaint Category Analysis
Displays the most frequently reported complaint categories.

### Geographical Analysis
Shows complaint distribution across NYC boroughs.

### Agency Workload Distribution
Compares the number of requests handled by different agencies.

### Time-Based Analysis
Examines complaint creation patterns by weekday and hour.

### Monthly Overview
Displays the available data coverage and total request volume.

### Resolution Time Analysis
Visualizes the distribution of resolution durations and highlights potential outliers.

## 5. Interactive Features

- Sidebar navigation for accessing dashboard sections.
- Interactive Plotly charts.
- Visual KPI cards.
- Organized analytical sections.
- Monthly data coverage note.

## 6. Data Coverage

The dashboard currently uses 105,000 service requests from December 2026 only.

Since the dataset contains one month of data, long-term and seasonal trends are not available.

## 7. Purpose

The dashboard translates SQL and statistical analysis results into an accessible visual format, helping users explore complaint patterns and resolution characteristics across New York City.