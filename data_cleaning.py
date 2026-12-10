
import pandas as pd

# Load dataset
file_path = "Dataset/flight_data_2024_sample.csv"
df = pd.read_csv(file_path)

print("Original Dataset Shape:", df.shape)

# Step 1: Remove duplicate rows
duplicate_count = df.duplicated().sum()

print("\nDuplicate Rows:", duplicate_count)

df = df.drop_duplicates()

# Step 2: Remove extra spaces from text columns
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Step 3: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Save cleaned dataset
df.to_csv("Dataset/cleaned_flight_data.csv", index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("\nCleaned dataset saved successfully!")

