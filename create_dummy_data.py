import os
import pandas as pd

# Make sure the data folder exists
os.makedirs("data", exist_ok=True)

# Create a dummy dataset
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma"],
    "Age": [25, 30, 22, 35, 28],
    "Score": [85, 90, 78, 92, 88]
}

df = pd.DataFrame(data)

# Save it as a CSV file
csv_path = "data/sample_data.csv"
df.to_csv(csv_path, index=False)

print(f"Dummy dataset created at: {csv_path}")
