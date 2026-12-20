
import pandas as pd

df = pd.read_csv("data/cleaned_instagram_data.csv")

# Convert datetime column
df["post_datetime"] = pd.to_datetime(
    df["post_datetime"], errors="coerce"
)

print("----- DATA QUALITY VALIDATION -----")

# 1. Check duplicate post IDs
print("\nDuplicate Post IDs:")
print(df["post_id"].duplicated().sum())

# 2. Check negative values
numeric_columns = [
    "follower_count", "likes", "comments", "shares",
    "saves", "reach", "impressions",
    "followers_gained", "caption_length", "hashtags_count"
]

print("\nNegative Values:")
for col in numeric_columns:
    print(col, ":", (df[col] < 0).sum())

# 3. Check zero reach
print("\nZero Reach:", (df["reach"] == 0).sum())

# 4. Check post hour
print("\nInvalid Post Hours:",
      ((df["post_hour"] < 0) |
       (df["post_hour"] > 23)).sum())

# 5. Check CTA values
print("\nCTA Values:")
print(df["has_call_to_action"].value_counts())

# 6. Check date consistency
date_values = pd.to_datetime(
    df["post_date"], errors="coerce"
).dt.date

print("\nDate Mismatches:",
      (date_values != df["post_datetime"].dt.date).sum())

# 7. Check hour consistency
print("Hour Mismatches:",
      (df["post_hour"] != df["post_datetime"].dt.hour).sum())

# 8. Check day consistency
expected_days = df["post_datetime"].dt.day_name().str.lower()
actual_days = df["day_of_week"].str.strip().str.lower()

print("Day Mismatches:",
      (expected_days != actual_days).sum())

# 9. Check engagement rate
calculated_rate = (
    (df["likes"] + df["comments"] +
     df["shares"] + df["saves"])
    / df["reach"].replace(0, pd.NA)
) * 100

print("\nStored Engagement Rate Summary:")
print(df["engagement_rate"].describe())

print("\nCalculated Engagement Rate Summary:")
print(calculated_rate.describe())

print("\nRows where stored and calculated rates differ:")
print(
    (~(df["engagement_rate"].round(4) ==
       calculated_rate.round(4))).sum()
)

# 10. Performance label distribution
print("\nPerformance Bucket Distribution:")
print(df["performance_bucket_label"].value_counts())


print("\n----- ENGAGEMENT RATE INVESTIGATION -----")

comparison = df[
    ["post_id", "likes", "comments", "shares",
     "saves", "reach", "engagement_rate"]
].copy()

comparison["calculated_rate"] = (
    (comparison["likes"] + comparison["comments"] +
     comparison["shares"] + comparison["saves"])
    / comparison["reach"]
)

print(comparison.head(10).to_string(index=False))

print("\nStored rate multiplied by 100:")
print((df["engagement_rate"] * 100).head(10))

print("\nDifference between stored rate and calculated ratio:")
print(
    (df["engagement_rate"] -
     comparison["calculated_rate"]).abs().describe()
)
# PERFORMANCE LABEL INVESTIGATION

print("\n----- PERFORMANCE LABEL INVESTIGATION -----")

label_analysis = df.groupby("performance_bucket_label").agg(
    min_engagement=("calculated_engagement_rate", "min"),
    max_engagement=("calculated_engagement_rate", "max"),
    min_likes=("likes", "min"),
    max_likes=("likes", "max"),
    min_reach=("reach", "min"),
    max_reach=("reach", "max")
).round(2)

print(label_analysis)
