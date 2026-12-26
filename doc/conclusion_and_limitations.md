# Project Conclusion, Limitations and Recommendations

## 1. Conclusion

Urban Pulse is an end-to-end data analytics project developed to explore NYC 311 service request patterns and resolution characteristics.

The project uses Python, MySQL and Streamlit to collect, clean, store, analyze and visualize 105,000 service requests.

The analysis explores complaint categories, agency workload, geographical distribution, request timing and resolution performance across New York City.

The findings highlight variations in complaint volume and resolution duration across different categories, agencies and boroughs.

## 2. Key Observations

- Illegal Parking was the most frequently reported complaint category, with 18,107 requests.
- NYPD and HPD together accounted for approximately 70.6% of recorded requests.
- Brooklyn recorded the highest complaint volume, with 33,300 requests.
- Thursday recorded the highest request volume, followed by Friday.
- Resolution times showed a positively skewed distribution.
- Heat/Hot Water combined high complaint volume with a relatively long median resolution time.
- Approximately 49.6% of valid resolution records were resolved within three hours.

## 3. Project Limitations

### Limited Data Coverage
The dataset covers December 2026 only. Therefore, annual trends, seasonal patterns and long-term changes cannot be established.

### Missing Values
Some records contain missing geographical coordinates and resolution timestamps, which limit certain analyses.

### Resolution Time Interpretation
Resolution duration is calculated using recorded creation and closure timestamps. It may not fully represent the actual time taken to address an issue.

### Agency Comparisons
Different agencies handle different types and complexities of complaints. Differences in median resolution time should not be interpreted as direct performance rankings.

### Complaint Reporting Bias
The dataset represents reported service requests rather than the actual prevalence of issues across New York City.

### Closure Status
A request recorded as Closed does not necessarily indicate that the resident was satisfied with the outcome.

## 4. Recommendations and Future Enhancements

- Include multiple months or years of data to analyze long-term and seasonal trends.
- Integrate geographical mapping to identify complaint hotspots.
- Develop detailed agency and complaint-category comparisons.
- Monitor resolution-time patterns over longer periods.
- Implement automated data extraction and scheduled dashboard updates.
- Explore predictive analytics to estimate service request resolution durations.

## 5. Final Summary

Urban Pulse demonstrates a complete data analytics workflow involving data collection, preprocessing, database management, SQL investigations, statistical analysis and interactive visualization.

The project showcases the practical application of Python, SQL, MySQL and data visualization techniques to a real-world public service dataset.

It provides an analytical foundation for understanding NYC 311 service request patterns and identifying areas that may require further investigation.