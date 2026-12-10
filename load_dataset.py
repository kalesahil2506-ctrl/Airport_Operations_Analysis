import pandas as pd
import os

# Get the main project folder
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset file path
file_path = os.path.join(
    project_folder,
    "Dataset",
    "cleaned_flight_data.csv"
)

# Load dataset
df = pd.read_csv(file_path)

print("FIRST 5 ROWS:")
print(df.head())

print("\nTOTAL ROWS AND COLUMNS:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns)

print("\nDATASET INFORMATION:")
df.info()