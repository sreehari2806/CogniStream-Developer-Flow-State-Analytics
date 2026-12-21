
import polars as pl

# File locations
input_path = "data/raw/ingested_developer_events.csv"
output_path = "data/processed/cleaned_events.csv"

# Load raw mock API developer activity data
df = pl.read_csv(input_path)

# Convert event_timestamp from string to datetime
df = df.with_columns(
    pl.col("event_timestamp").str.to_datetime(time_zone="UTC")
)

# Remove duplicate event IDs
df = df.unique(subset=["event_id"])

# Sort events by timestamp
df = df.sort("event_timestamp")

# Save the cleaned dataset
df.write_csv(output_path)

# Display the results
print("Data cleaning completed successfully!")
print("\nCleaned Dataset:")
print(df)

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nSaved cleaned data to:")
print(output_path)
