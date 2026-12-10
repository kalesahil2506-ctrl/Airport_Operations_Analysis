import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(
    project_folder,
    "Dataset",
    "final_flight_data.csv"
)

df = pd.read_csv(file_path)

# Count flights by airline
airline_counts = df["op_unique_carrier"].value_counts().head(10)

# Create bar chart
plt.figure(figsize=(10, 5))

airline_counts.plot(kind="bar")

plt.title("Top 10 Airlines by Number of Flights")
plt.xlabel("Airline")
plt.ylabel("Number of Flights")

plt.xticks(rotation=45)
plt.tight_layout()

# Save graph
output_path = os.path.join(
    project_folder,
    "Screenshots",
    "top_airlines.png"
)

plt.savefig(output_path)

plt.show()

print("Graph created and saved successfully!")