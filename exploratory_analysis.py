
import pandas as pd

# Step 1: Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_flight_data.csv")

# Step 2: Display first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Step 3: Total rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Step 4: Display column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Step 5: Dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# Step 6: Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Step 7: Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())
# Step 8: Flight Data Analysis

print("\nTOTAL FLIGHTS:")
print(len(df))

print("\nUNIQUE VALUES IN EACH COLUMN:")
print(df.nunique())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

print("\nNUMERIC COLUMN AVERAGES:")
print(df.select_dtypes(include="number").mean())
# Step 9: Display all column names

print("\nALL DATASET COLUMNS:")
for col in df.columns:
    print(col)

# Step 10: Flight Delay Analysis

print("\nFLIGHT DELAY ANALYSIS")

# Calculate average delay for numeric columns
delay_columns = [
    "departure_delay",
    "arrival_delay"
]

for col in delay_columns:
    if col in df.columns:
        print("\nAverage", col, ":", df[col].mean())

# Display delay-related columns
print("\nDELAY COLUMNS:")
for col in df.columns:
    if "delay" in col.lower():
        print(col)
