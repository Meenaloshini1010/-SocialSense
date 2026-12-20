
import pandas as pd
import sqlite3

df = pd.read_csv("data/cleaned_instagram_data.csv")

connection = sqlite3.connect("database/socialsense.db")

df.to_sql("instagram_posts", connection, if_exists="replace", index=False)

print("Dataset successfully imported into SQLite!")

cursor = connection.cursor()

query = "SELECT COUNT(*) FROM instagram_posts;"

cursor.execute(query)

result = cursor.fetchone()

print("Total Posts:", result[0])

# SQL QUERY 2 - POSTS BY MEDIA TYPE

query = """
SELECT
    media_type,
    COUNT(*) AS total_posts
FROM instagram_posts
GROUP BY media_type
ORDER BY total_posts DESC;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n----- POSTS BY MEDIA TYPE -----")

for row in results:
    print(row[0], ":", row[1])

# SQL QUERY 3 - ENGAGEMENT BY CONTENT CATEGORY

query = """
SELECT
    content_category,
    ROUND(AVG(calculated_engagement_rate), 2) AS average_engagement
FROM instagram_posts
GROUP BY content_category
ORDER BY average_engagement DESC;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n----- ENGAGEMENT BY CONTENT CATEGORY -----")

for row in results:
    print(row[0], ":", row[1], "%")

# SQL QUERY 4 - ENGAGEMENT BY DAY

query = """
SELECT
    day_of_week,
    COUNT(*) AS total_posts,
    ROUND(AVG(calculated_engagement_rate), 2) AS average_engagement
FROM instagram_posts
GROUP BY day_of_week
ORDER BY average_engagement DESC;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n----- ENGAGEMENT BY DAY -----")

for row in results:
    print(row[0], "| Posts:", row[1], "| Engagement:", row[2], "%")

# SQL QUERY 5 - CTA PERFORMANCE

query = """
SELECT
    has_call_to_action,
    COUNT(*) AS total_posts,
    ROUND(AVG(likes), 2) AS average_likes,
    ROUND(AVG(comments), 2) AS average_comments,
    ROUND(AVG(calculated_engagement_rate), 2) AS average_engagement
FROM instagram_posts
GROUP BY has_call_to_action
ORDER BY has_call_to_action;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n----- CTA PERFORMANCE -----")

for row in results:
    cta_status = "Without CTA" if row[0] == 0 else "With CTA"

    print(
        cta_status,
        "| Posts:", row[1],
        "| Likes:", row[2],
        "| Comments:", row[3],
        "| Engagement:", row[4], "%"
    )

# SQL QUERY 6 - ACCOUNT TYPE COMPARISON

query = """
SELECT
    account_type,
    COUNT(*) AS total_posts,
    ROUND(AVG(likes), 2) AS average_likes,
    ROUND(AVG(reach), 2) AS average_reach,
    ROUND(AVG(calculated_engagement_rate), 2) AS average_engagement
FROM instagram_posts
GROUP BY account_type
ORDER BY average_engagement DESC;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n----- ACCOUNT TYPE COMPARISON -----")

for row in results:
    print(
        row[0],
        "| Posts:", row[1],
        "| Likes:", row[2],
        "| Reach:", row[3],
        "| Engagement:", row[4], "%"
    )

# SQL QUERY 7 - BEST POSTING HOUR

query = """
SELECT
    post_hour,
    COUNT(*) AS total_posts,
    ROUND(AVG(calculated_engagement_rate), 2) AS average_engagement
FROM instagram_posts
GROUP BY post_hour
ORDER BY average_engagement DESC
LIMIT 5;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n----- TOP 5 POSTING HOURS -----")

for row in results:
    print(
        row[0], "Hours",
        "| Posts:", row[1],
        "| Engagement:", row[2], "%"
    )

# SQL QUERY 8 - PERFORMANCE CATEGORY ANALYSIS

query = """
SELECT
    performance_bucket_label,
    COUNT(*) AS total_posts,
    ROUND(AVG(likes), 2) AS average_likes,
    ROUND(AVG(comments), 2) AS average_comments,
    ROUND(AVG(shares), 2) AS average_shares,
    ROUND(AVG(calculated_engagement_rate), 2) AS average_engagement
FROM instagram_posts
GROUP BY performance_bucket_label
ORDER BY average_engagement DESC;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n----- PERFORMANCE CATEGORY ANALYSIS -----")

for row in results:
    print(
        row[0],
        "| Posts:", row[1],
        "| Likes:", row[2],
        "| Comments:", row[3],
        "| Shares:", row[4],
        "| Engagement:", row[5], "%"
    )
connection.close()

