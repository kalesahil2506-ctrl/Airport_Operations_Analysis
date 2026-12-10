
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_flight_data.csv")

# Step 2: Select delay columns
delay_columns = [
    "carrier_delay",
    "weather_delay",
    "nas_delay",
    "security_delay",
    "late_aircraft_delay"
]

# Step 3: Check available columns
available_columns = [
    col for col in delay_columns if col in df.columns
]

if len(available_columns) == 0:
    print("No delay columns found!")
else:
    # Step 4: Calculate average delay
    average_delay = df[available_columns].mean()

    # Step 5: Create bar chart
    plt.figure(figsize=(10, 5))
    average_delay.plot(kind="bar")

    plt.title("Average Flight Delay Reasons")
    plt.xlabel("Delay Reasons")
    plt.ylabel("Average Delay (Minutes)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Step 6: Save graph
    plt.savefig("Reports/average_delay_reasons.png")

    plt.show()

    print("Graph saved successfully!")

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_flight_data.csv")

# Step 2: Select delay columns
delay_columns = [
    "carrier_delay",
    "weather_delay",
    "nas_delay",
    "security_delay",
    "late_aircraft_delay"
]

# Step 3: Check available columns
available_columns = [
    col for col in delay_columns if col in df.columns
]

if len(available_columns) == 0:
    print("No delay columns found!")
else:
    # Step 4: Calculate average delay
    average_delay = df[available_columns].mean()

    # Step 5: Create bar chart
    plt.figure(figsize=(10, 5))
    average_delay.plot(kind="bar")

    plt.title("Average Flight Delay Reasons")
    plt.xlabel("Delay Reasons")
    plt.ylabel("Average Delay (Minutes)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Step 6: Save graph
    plt.savefig("Reports/average_delay_reasons.png")

    plt.show()

    print("Graph saved successfully!")

# Step 7: Airline-wise Flight Analysis

# Find airline column
airline_columns = [
    "airline",
    "airline_name",
    "carrier",
    "carrier_name",
    "op_unique_carrier",
    "reporting_airline"
]

airline_col = None

for col in airline_columns:
    if col in df.columns:
        airline_col = col
        break

if airline_col:
    airline_count = df[airline_col].value_counts().head(10)

    plt.figure(figsize=(10, 5))
    airline_count.plot(kind="bar")

    plt.title("Top 10 Airlines by Flight Count")
    plt.xlabel("Airline")
    plt.ylabel("Number of Flights")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("Reports/airline_flight_count.png")
    plt.show()

    print("Airline analysis completed!")

else:
    print("Airline column not found.")
    print("Available columns:", df.columns.tolist())

# Step 7: Airline-wise Flight Analysis

# Find airline column
airline_columns = [
    "airline",
    "airline_name",
    "carrier",
    "carrier_name",
    "op_unique_carrier",
    "reporting_airline"
]

airline_col = None

for col in airline_columns:
    if col in df.columns:
        airline_col = col
        break

if airline_col:
    airline_count = df[airline_col].value_counts().head(10)

    plt.figure(figsize=(10, 5))
    airline_count.plot(kind="bar")

    plt.title("Top 10 Airlines by Flight Count")
    plt.xlabel("Airline")
    plt.ylabel("Number of Flights")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("Reports/airline_flight_count.png")
    plt.show()

    print("Airline analysis completed!")

else:
    print("Airline column not found.")
    print("Available columns:", df.columns.tolist())
print("AVAILABLE COLUMNS:")
print(df.columns.tolist())

# Step 7: Airline-wise Flight Analysis

print("\nAIRLINE-WISE FLIGHT ANALYSIS")

# Count flights for each airline
airline_count = df["op_unique_carrier"].value_counts().head(10)

print(airline_count)

# Create bar chart
plt.figure(figsize=(10, 5))

airline_count.plot(kind="bar")

plt.title("Top 10 Airlines by Flight Count")
plt.xlabel("Airline Code")
plt.ylabel("Total Flights")

plt.xticks(rotation=45)
plt.tight_layout()

# Save graph
plt.savefig("Reports/airline_flight_count.png")

plt.show()

print("Airline graph saved successfully!")

# Step 8: Departure Delay Analysis

print("\nDEPARTURE DELAY ANALYSIS")

average_departure = df["dep_delay"].mean()

print("Average Departure Delay:", average_departure)

plt.figure(figsize=(8, 5))
plt.hist(df["dep_delay"].dropna(), bins=30)

plt.title("Departure Delay Distribution")
plt.xlabel("Departure Delay (Minutes)")
plt.ylabel("Number of Flights")

plt.tight_layout()
plt.savefig("Reports/departure_delay.png")
plt.show()

print("Departure delay graph saved!")

# Step 8: Departure Delay Analysis

print("\nDEPARTURE DELAY ANALYSIS")

# Calculate average departure delay
average_departure = df["dep_delay"].mean()

print("Average Departure Delay:", average_departure)

# Create histogram
plt.figure(figsize=(10, 5))

plt.hist(df["dep_delay"].dropna(), bins=30)

plt.title("Departure Delay Distribution")
plt.xlabel("Departure Delay (Minutes)")
plt.ylabel("Number of Flights")

plt.tight_layout()

# Save graph
plt.savefig("Reports/departure_delay.png")

plt.show()

print("Departure delay graph saved successfully!")

# Step 9: Arrival Delay Analysis

print("\nARRIVAL DELAY ANALYSIS")

# Calculate average arrival delay
average_arrival = df["arr_delay"].mean()

print("Average Arrival Delay:", average_arrival)

# Create histogram
plt.figure(figsize=(10, 5))

plt.hist(df["arr_delay"].dropna(), bins=30)

plt.title("Arrival Delay Distribution")
plt.xlabel("Arrival Delay (Minutes)")
plt.ylabel("Number of Flights")

plt.tight_layout()

# Save graph
plt.savefig("Reports/arrival_delay.png")

plt.show()

print("Arrival delay graph saved successfully!")

# Step 10: Departure vs Arrival Delay Comparison

print("\nDEPARTURE VS ARRIVAL DELAY")

departure_avg = df["dep_delay"].mean()
arrival_avg = df["arr_delay"].mean()

print("Average Departure Delay:", departure_avg)
print("Average Arrival Delay:", arrival_avg)

# Create comparison chart
plt.figure(figsize=(8, 5))

plt.bar(
    ["Departure Delay", "Arrival Delay"],
    [departure_avg, arrival_avg]
)

plt.title("Departure vs Arrival Delay Comparison")
plt.xlabel("Delay Type")
plt.ylabel("Average Delay (Minutes)")

plt.tight_layout()

plt.savefig("Reports/delay_comparison.png")
plt.show()

print("Delay comparison graph saved successfully!")
