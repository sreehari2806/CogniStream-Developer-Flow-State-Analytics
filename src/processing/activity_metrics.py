import polars as pl

# Load cleaned developer activity data
file_path = "data/processed/cleaned_events.csv"
df = pl.read_csv(file_path, try_parse_dates=True)

# Calculate overall metrics
total_events = df.height
total_developers = df["developer_id"].n_unique()

# Calculate event counts by type
events_by_type = (
    df.group_by("event_type")
    .len()
    .rename({"len": "event_count"})
    .sort("event_type")
)

# Calculate event counts by source
events_by_source = (
    df.group_by("source")
    .len()
    .rename({"len": "event_count"})
    .sort("source")
)

# Save event counts into separate CSV files
events_by_type.write_csv("data/processed/events_by_type.csv")
events_by_source.write_csv("data/processed/events_by_source.csv")

# Display results
print("COGNISTREAM - DEVELOPER ACTIVITY METRICS")
print("\nTotal Events:", total_events)
print("Total Developers:", total_developers)

print("\nEvents by Type:")
print(events_by_type)

print("\nEvents by Source:")
print(events_by_source)

print("\nAnalytics CSV files saved successfully!")
