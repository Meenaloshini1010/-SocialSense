
import pandas as pd

# Load original dataset
df = pd.read_csv("data/Instagram_Analytics.csv")

# Make a copy
cleaned_df = df.copy()

# Convert date columns
cleaned_df["post_datetime"] = pd.to_datetime(
    cleaned_df["post_datetime"], errors="coerce"
)

cleaned_df["post_date"] = pd.to_datetime(
    cleaned_df["post_date"], errors="coerce"
)

# Create calculated engagement rate
cleaned_df["calculated_engagement_rate"] = (
    (
        cleaned_df["likes"]
        + cleaned_df["comments"]
        + cleaned_df["shares"]
        + cleaned_df["saves"]
    )
    / cleaned_df["reach"]
) * 100

# Remove duplicate post IDs if any
cleaned_df = cleaned_df.drop_duplicates(
    subset=["post_id"]
)

# Save cleaned dataset
cleaned_df.to_csv(
    "data/cleaned_instagram_data.csv",
    index=False
)

print("Data cleaning completed!")

print("Original shape:", df.shape)
print("Cleaned shape:", cleaned_df.shape)

print("\nNew columns:")
print(cleaned_df.columns.tolist())

print("\nOriginal dataset preserved.")
