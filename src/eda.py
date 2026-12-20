
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/cleaned_instagram_data.csv")

# Group data by media type
media_analysis = df.groupby("media_type").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_comments=("comments", "mean"),
    average_shares=("shares", "mean"),
    average_saves=("saves", "mean"),
    average_engagement=("calculated_engagement_rate", "mean")
).round(2)

print("----- MEDIA TYPE ANALYSIS -----")
print(media_analysis)

# Visualize average engagement
plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="media_type",
    y="calculated_engagement_rate",
    estimator="mean"
)

plt.title("Average Engagement Rate by Media Type")
plt.xlabel("Media Type")
plt.ylabel("Average Engagement Rate (%)")

plt.tight_layout()
plt.show()


# ANALYSIS 2: Content Category Analysis

category_analysis = df.groupby("content_category").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_comments=("comments", "mean"),
    average_shares=("shares", "mean"),
    average_engagement=(
        "calculated_engagement_rate", "mean"
    )
).round(2)

category_analysis = category_analysis.sort_values(
    by="average_engagement",
    ascending=False
)

print("\n----- CONTENT CATEGORY ANALYSIS -----")
print(category_analysis)


# Improved Category Engagement Chart

plt.figure(figsize=(10, 6))

sns.barplot(
    x=category_analysis["average_engagement"],
    y=category_analysis.index
)

plt.title("Average Engagement Rate by Content Category")
plt.xlabel("Average Engagement Rate (%)")
plt.ylabel("Content Category")

# Focus on the small differences
plt.xlim(5.4, 5.8)

plt.tight_layout()
plt.show()


# ANALYSIS 3: Day-wise Engagement Analysis

day_analysis = df.groupby("day_of_week").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_comments=("comments", "mean"),
    average_engagement=(
        "calculated_engagement_rate", "mean"
    )
).round(2)

# Arrange days in calendar order
day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

day_analysis = day_analysis.reindex(day_order)

print("\n----- DAY-WISE ENGAGEMENT ANALYSIS -----")
print(day_analysis)

# Visualization
plt.figure(figsize=(10, 5))

sns.barplot(
    x=day_analysis.index,
    y=day_analysis["average_engagement"]
)

plt.title("Average Engagement by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Average Engagement Rate (%)")

plt.tight_layout()
plt.show()

# ANALYSIS 4 - TRAFFIC SOURCE ANALYSIS

traffic_analysis = df.groupby("traffic_source").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_reach=("reach", "mean"),
    average_impressions=("impressions", "mean"),
    average_engagement=("calculated_engagement_rate", "mean")
).round(2)

traffic_analysis = traffic_analysis.sort_values(
    by="average_engagement",
    ascending=False
)

print("\n----- TRAFFIC SOURCE ANALYSIS -----")
print(traffic_analysis)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=traffic_analysis.index,
    y=traffic_analysis["average_engagement"]
)

plt.title("Average Engagement by Traffic Source")
plt.xlabel("Traffic Source")
plt.ylabel("Average Engagement Rate (%)")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()

# ANALYSIS 5 - CTA ANALYSIS

cta_analysis = df.groupby("has_call_to_action").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_comments=("comments", "mean"),
    average_shares=("shares", "mean"),
    average_engagement=("calculated_engagement_rate", "mean")
).round(2)

cta_analysis.index = cta_analysis.index.map({
    0: "Without CTA",
    1: "With CTA"
})

print("\n----- CTA ANALYSIS -----")
print(cta_analysis)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=cta_analysis.index,
    y=cta_analysis["average_engagement"]
)

plt.title("Average Engagement: With CTA vs Without CTA")
plt.xlabel("Call to Action")
plt.ylabel("Average Engagement Rate (%)")

plt.tight_layout()
plt.show()

# ANALYSIS 6 - PERFORMANCE BUCKET ANALYSIS

performance_analysis = df.groupby("performance_bucket_label").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_comments=("comments", "mean"),
    average_shares=("shares", "mean"),
    average_engagement=("calculated_engagement_rate", "mean")
).round(2)

print("\n----- PERFORMANCE BUCKET ANALYSIS -----")
print(performance_analysis)

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="performance_bucket_label",
    order=["low", "medium", "high", "viral"]
)

plt.title("Distribution of Posts by Performance Bucket")
plt.xlabel("Performance Category")
plt.ylabel("Number of Posts")

plt.tight_layout()
plt.show()

# ANALYSIS 7 - POSTING HOUR ANALYSIS

hour_analysis = df.groupby("post_hour").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_comments=("comments", "mean"),
    average_engagement=("calculated_engagement_rate", "mean")
).round(2)

print("\n----- POSTING HOUR ANALYSIS -----")
print(hour_analysis)

plt.figure(figsize=(12, 5))

sns.lineplot(
    x=hour_analysis.index,
    y=hour_analysis["average_engagement"],
    marker="o"
)

plt.title("Average Engagement by Posting Hour")
plt.xlabel("Posting Hour (24-hour format)")
plt.ylabel("Average Engagement Rate (%)")
plt.xticks(range(0, 24))

plt.tight_layout()
plt.show()

# ANALYSIS 8 - ACCOUNT TYPE ANALYSIS

account_analysis = df.groupby("account_type").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_comments=("comments", "mean"),
    average_shares=("shares", "mean"),
    average_reach=("reach", "mean"),
    average_engagement=("calculated_engagement_rate", "mean")
).round(2)

print("\n----- ACCOUNT TYPE ANALYSIS -----")
print(account_analysis)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=account_analysis.index,
    y=account_analysis["average_engagement"]
)

plt.title("Average Engagement by Account Type")
plt.xlabel("Account Type")
plt.ylabel("Average Engagement Rate (%)")

plt.tight_layout()
plt.show()