import pandas as pd
import numpy as np

# ==========================================
# Lab 4 Part 1: Pandas Tutorial Walkthrough
# Dataset: bikes.csv (Montreal Bike Paths)
# Duration: ~30 Minutes
# ==========================================

print("--- Step 1: Setup and Loading ---")
# 1. Load the dataset
# Handle the semicolon separator, French encoding, and date parsing.
df_bikes = pd.read_csv('bikes.csv', 
                       sep=';', 
                       encoding='latin1', 
                       parse_dates=['Date'], 
                       dayfirst=True, 
                       index_col='Date')

print("Dataset loaded. Shape:", df_bikes.shape)
print(df_bikes.head(3))


print("\n--- Step 2: Cleaning Data ---")
# 2a. Drop "Ghost" Columns
# The .info() shows columns with 0 non-null values. We drop them.
df_clean = df_bikes.dropna(axis=1, how='all')

# 2b. Renaming Columns
# The current column names contain French accents and are long.
# Standardize them to simple English names for easier coding.
print("Original columns:", df_clean.columns.tolist())

# Create a mapping or just assign a new list. 
# We have 7 active columns left. Rename them.
new_columns = [
    'Berri', 'Cote_Ste_Catherine', 'Maisonneuve_1', 
    'Maisonneuve_2', 'Du_Parc', 'Pierre_Dupuy', 'Rachel'
]

# Assign new columns. Note: Ensure the length matches the DataFrame columns.
df_clean.columns = new_columns

print("New column names:", df_clean.columns.tolist())


print("\n--- Step 3: Indexing & Selection ---")
# 3a. Select a specific column (Series)
berri_bikes = df_clean['Berri']

# 3b. Time-Series Slicing
# Select the first 10 days of August 2012
august_start = df_clean.loc['2012-08-01':'2012-08-10']
print("\nFirst 10 days of August 2012 (Head):")
print(august_start[['Berri', 'Rachel']].head())

# 3c. Conditional Selection
# Find days where 'Berri' path had very low usage (e.g., < 100 cyclists)
# This usually indicates bad weather or holidays.
low_traffic = df_clean[df_clean['Berri'] < 75]
print(f"\nNumber of days with < 75 cyclists on Berri: {len(low_traffic)}")
print("Dates of low traffic:\n", low_traffic.index.date)


print("\n--- Step 4: Feature Engineering (Arithmetic) ---")
# 4. Create a 'Total' column
# We want to know the total cyclists across all paths for each day.
# We sum across axis=1 (columns).
df_clean['Total_Cyclists'] = df_clean.sum(axis=1)

print("Added 'Total_Cyclists' column. New shape:", df_clean.shape)
print(df_clean[['Berri', 'Total_Cyclists']].head())


print("\n--- Step 5: Working with Date Components ---")
# 5. Extract Weekday Information
# The index is a DatetimeIndex, so we can extract attributes like .day_name(), .weekday, etc.

# Create a new column 'Weekday' containing 'Monday', 'Tuesday', etc.
df_clean['Weekday'] = df_clean.index.day_name()

print("Added 'Weekday' column:")
print(df_clean[['Total_Cyclists', 'Weekday']].head())


print("\n--- Step 6: Advanced Filtering (Weekend vs Weekday) ---")
# 6. Compare traffic on Sundays vs Mondays WITHOUT using GroupBy
# (We will use boolean masking instead)

# Create masks
is_sunday = df_clean['Weekday'] == 'Sunday'
is_monday = df_clean['Weekday'] == 'Monday'

# Filter data
sunday_data = df_clean[is_sunday]
monday_data = df_clean[is_monday]

# Calculate averages
avg_sunday_total = sunday_data['Total_Cyclists'].mean()
avg_monday_total = monday_data['Total_Cyclists'].mean()

print(f"Average Total Cyclists on Sundays: {avg_sunday_total:.2f}")
print(f"Average Total Cyclists on Mondays: {avg_monday_total:.2f}")

if avg_monday_total > avg_sunday_total:
    print("Conclusion: There is more commuter traffic (Mondays) than leisure traffic (Sundays).")
else:
    print("Conclusion: There is more leisure traffic (Sundays) than commuter traffic (Mondays).")


print("\n--- Step 7: Basic Plotting (Optional Visual Check) ---")
# 7. Quick Visualization
# Plot the 'Total_Cyclists' for the whole year to see seasonality
# Note: This will generate a plot window or inline image depending on your environment.
try:
    df_clean['Total_Cyclists'].plot(figsize=(10, 5), title="Montreal Cyclist Traffic (2012)")
    plt.ylabel("Daily Cyclists")
    plt.xlabel("Date")
    print("Plot generated successfully (check your output window).")
except Exception as e:
    print(f"Skipping plot generation: {e}")

print("\n--- End of Part 1 ---")