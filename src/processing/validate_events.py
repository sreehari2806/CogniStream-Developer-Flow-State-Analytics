import polars as pl

# Load the developer activity CSV file
file_path = "data/raw/developer_events.csv"

df = pl.read_csv(file_path)

# Display the dataset
print("Developer Activity Dataset:")
print(df)

# Display basic information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

# Check for missing values
print("\nMissing Values:")
print(df.null_count())

# Count events by source
print("\nEvents by Source:")
print(df.group_by("source").len().sort("source"))
