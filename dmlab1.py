# -*- coding: utf-8 -*-

import pandas as pd
 import numpy as np
 import matplotlib.pyplot as plt
 import seaborn as sns
 data = pd.read_csv('/content/temperatures.csv')
 print(data)

new_rows = pd.DataFrame({
    "YEAR": [2023, 2024, 2025, 2026, 2027],
    "JAN": [27.3, 26.8, 27.0, np.nan, 26.9],
    "FEB": [30.1, 29.9, np.nan, 30.2, 30.0],
    "MAR": [24.2, 25.4, np.nan, 23.8, 24.9],
    "APR": [31.8, 32.1, np.nan, 31.5, 32.0],
    "MAY": [32.5, 33.0, 33.3, 33.2, np.nan],
    "JUN": [30.9, 31.4, 31.7, 32.4, 30.2],
    "JUL": [np.nan, 30.5, 31.0, 30.2, 30.8],
    "AUG": [30.4, 30.8, 30.3, np.nan, 30.7],
    "SEP": [28.5, 29.1, 30.2, np.nan, 28.7],
    "OCT": [29.8, 29.7, 29.5, 29.6, 29.4],
    "NOV": [22.5, np.nan, 23.1, 24.3, 22.7],
    "DEC": [24.5, np.nan, 24.1, 24.3, 24.0],
    "ANNUAL": [29.5, 29.8, 29.7, 29.4, 29.3],
    "JAN-FEB":[27.2, 28.0, 27.5, 27.6, 27.3],
    "MAR-MAY": [31.0, 31.5, 30.8, 30.9, 31.2],
    "JUN-SEP": [30.6, 30.7, 30.7, 30.4, 30.7],
    "OCT-DEC": [23.4, 25.4, 23.1, 24.0, 23.8]
 })
data_with_nulls = pd.concat([data, new_rows], ignore_index = True)
print(data_with_nulls)

nan_counts = data_with_nulls.isna().sum()
print(nan_counts)
total_nan = data_with_nulls.isna().sum().sum()
print(f"\nTotal number of NaN values: {total_nan}")

# Remove rows with NULL values
 data_cleaned_dropna = data_with_nulls.dropna()
 print(data_cleaned_dropna)

# Fill NULL values with column means
 data_cleaned = data_with_nulls.fillna(data_with_nulls.mean())
 print(data_cleaned)

# Forward-fill NULL values
data_cleaned_ffill = data_with_nulls.fillna(method='ffill')
print(data_cleaned_ffill)

# Scatter Plot
 plt.figure(figsize = (10, 6))
 plt.scatter(
    data_cleaned["YEAR"],
    data_cleaned["ANNUAL"],
    marker = 'D',
    s =np.sqrt(data_cleaned["ANNUAL"]) * 10,
    color = 'red',
    alpha = 0.8
 )
 plt.xlabel("Year")
 plt.ylabel("Annual Temperature")
 plt.title("Scatter Plot: Year vs Annual Temperature")
 plt.grid()
 plt.show()

# Bar Chart to show average annual temperature
 annual_avg = data_cleaned.groupby("YEAR")["ANNUAL"].mean()
 plt.figure(figsize=(30, 10))
 annual_avg.plot(kind = 'bar', color = 'green')
 plt.xlabel("Year")
 plt.ylabel("Average Annual Temperature")
 plt.title("Average Annual Temperature by Year")
 plt.xticks(rotation = 45)
 plt.tight_layout()
 plt.show()

# Temperature Range for each month
 month_cols = data_cleaned.columns[1:13]
 temp_range = data_cleaned[month_cols].max() - data_cleaned[month_cols].min()
 print("Temperature Range for each month\n", temp_range)

# Standard Deviation and Variance of Temperatures for each month
std_dev = data_cleaned[month_cols].std()
variance = data_cleaned[month_cols].var()
print("\nStandard Deviation\n", std_dev)
print("\nVariance:\n", variance)

# Median Annual Temperatures for 2010-2020
median_2010_2020 = data_cleaned[(data_cleaned["YEAR"] >= 2010) & (data_cleaned["YEAR"] <= 2020)]["ANNUAL"].median()
print("\nMedian Annual Temperature (2010-2020):", median_2010_2020)

# Year wise average temperature for each season
 seasonal_avg = data_cleaned.groupby("YEAR")[["JAN-FEB", "MAR-MAY", "JUN-SEP", "OCT-DEC"]].mean()
 print("\nYear-wise Average Temperature for each Season:\n", seasonal_avg)

# Count of years with annual temperatures above 25 degree celsius
count_above_25 = (data_cleaned["ANNUAL"] > 25).sum()
print("\nNumber of Years with Annual Temperature above 25°C:", count_above_25)

# Mode temperatures for July
july_mode = data_cleaned["JUL"].mode()[0]
print("\nMode Temperature for July:", july_mode)

# Histogram for minimum and maximum temperatures
 temp_stats = data_cleaned[month_cols].agg(["min", "max"]).T.reset_index()
 temp_stats.columns = ["Month", "Min_Temp", "Max_Temp"]
 plt.figure(figsize=(14, 8))
 plt.hist(temp_stats["Min_Temp"], bins=10, alpha=0.5, label='Min Temp')
 plt.hist(temp_stats["Max_Temp"], bins=10, alpha=0.5, label='Max Temp', color='red')
 plt.xlabel("Temperature")
 plt.ylabel("Frequency")
 plt.title("Histogram of Minimum and Maximum Temperatures")
 plt.legend()
 plt.show()

# Select only the month columns for the heatmap
 month_cols = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
 # Create the heatmap with larger height
 plt.figure(figsize=(12, 8))
 sns.heatmap(
    data_cleaned[month_cols],
    cmap="coolwarm",
    annot=False,
    xticklabels=month_cols,
    yticklabels=data_cleaned["YEAR"]
)
plt.title("Heatmap: Monthly Temperatures by Year")
plt.xlabel("Months", fontsize = 14)
plt.ylabel("Years", fontsize = 14)
plt.tick_params(axis = 'y', labelsize = 10)
plt.show()
