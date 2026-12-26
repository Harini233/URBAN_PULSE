# Urban Pulse – NYC 311 Complaint Analytics

## Project Overview

Urban Pulse is a data analytics project that explores NYC 311 service request data to understand complaint patterns, agency workload, geographical distribution and resolution performance across New York City.

The project uses Python, MySQL and Streamlit to collect, process, analyze and visualize service request data.

## Project Objectives

- Analyze the volume and distribution of 311 service requests.
- Identify the most frequently reported complaint categories.
- Understand complaint distribution across NYC boroughs.
- Examine agency workload and recorded closure rates.
- Analyze complaint resolution times and identify potential outliers.
- Build an interactive dashboard to communicate analytical findings.

## Technologies Used

- **Python** – Data extraction, cleaning and analysis.
- **Pandas & NumPy** – Data manipulation.
- **MySQL** – Data storage and SQL analysis.
- **Streamlit** – Interactive dashboard.
- **Plotly** – Data visualization.

## Dataset Overview

- **Dataset:** NYC 311 Service Requests
- **Records analyzed:** 105,000
- **Data coverage:** December 2026
- **Geographical scope:** New York City
- **Storage:** MySQL database (`urban_pulse`)

## Project Workflow

1. Data extraction from NYC Open Data.
2. Data inspection and quality assessment.
3. Data cleaning and feature engineering.
4. Loading processed data into MySQL.
5. SQL-based analytical investigations.
6. Statistical analysis using Python.
7. Interactive dashboard development.

## Key Analytical Areas

- Complaint category analysis
- Borough-wise complaint distribution
- Agency workload analysis
- Weekday and hourly demand patterns
- Complaint status distribution
- Resolution-time analysis
- Recorded closure-rate comparison
- Resolution-time outlier investigation

## Data Limitations

The current dataset covers December 2026 only. Therefore, long-term trends and seasonal patterns cannot be established.

Recorded service requests represent reported complaints, not the actual prevalence of issues across the city. Resolution times and closure rates should also be interpreted in the context of differences between complaint categories and agencies.

## Project Status

Dashboard development and analytical investigations have been completed. Documentation and final project organization are in progress.