import pandas as pd
import numpy as np
import pymannkendall as mk

# Load data
file_path = "temperature.xlsx.csv"
df = pd.read_csv(file_path)

# Inspect columns
print(df.columns)

# ---- Adjust column names accordingly ----
# Example assumption: 'YEAR', 'MO', 'LST'
df['Date'] = pd.to_datetime(df[['parameter', 'year''jan' 'feb' 'mar' 'apr' 'may' 'jun' ' jul' ' aug' 'sep' 'oct' 'nov' 'dec' 'maximum' 'minimum' 'average']].assign(DAY=1))

# Select relevant column
df = df[['Date', 'LST']].rename(columns={'LST': 'Value'})

# Sort and set index
df = df.sort_values('Date').set_index('Date')

# Handle missing values
df['Value'] = df['Value'].interpolate(method='linear')

# Optional: check continuity
full_range = pd.date_range(start=df.index.min(), end=df.index.max(), freq='MS')
df = df.reindex(full_range)
df['Value'] = df['Value'].interpolate()

# Final check
print(df.isna().sum())

# ---- Mann-Kendall Test ----
mk_result = mk.original_test(df['Value'])

print("Mann-Kendall Test Results:")
print(f"Trend: {mk_result.trend}")
print(f"p-value: {mk_result.p}")
print(f"Tau: {mk_result.Tau}")

# ---- Sen's Slope ----
print(f"Sen's slope: {mk_result.slope}")