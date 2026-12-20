
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# --------------------------------
# 1. LOAD DATASET
# --------------------------------

df = pd.read_csv("data/cleaned_instagram_data.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# --------------------------------
# 2. FIRST MODEL
# Pre-publication classification
# --------------------------------

features_before_post = [
    "account_type",
    "follower_count",
    "media_type",
    "content_category",
    "has_call_to_action",
    "post_hour",
    "day_of_week",
    "caption_length",
    "hashtags_count"
]

X = df[features_before_post]
y = df["performance_bucket_label"]

categorical_features = [
    "account_type",
    "media_type",
    "content_category",
    "day_of_week"
]

numerical_features = [
    "follower_count",
    "has_call_to_action",
    "post_hour",
    "caption_length",
    "hashtags_count"
]

preprocessor = ColumnTransformer(
    transformers=[
        ("categorical", OneHotEncoder(handle_unknown="ignore"),
         categorical_features),
        ("numerical", "passthrough", numerical_features)
    ]
)

model1 = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

model1.fit(X_train, y_train)

y_pred = model1.predict(X_test)

print("\n===== FIRST MODEL: PRE-PUBLICATION =====")
print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# --------------------------------
# 3. SECOND MODEL
# Post-publication classification
# --------------------------------

features_after_post = [
    "likes",
    "comments",
    "shares",
    "saves",
    "reach",
    "impressions",
    "followers_gained"
]

X2 = df[features_after_post]
y2 = df["performance_bucket_label"]

X2_train, X2_test, y2_train, y2_test = train_test_split(
    X2, y2,
    test_size=0.20,
    random_state=42,
    stratify=y2
)

model2 = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model2.fit(X2_train, y2_train)

y2_pred = model2.predict(X2_test)

print("\n===== SECOND MODEL: POST-PUBLICATION =====")
print("Accuracy:", round(accuracy_score(y2_test, y2_pred) * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y2_test, y2_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y2_test, y2_pred))

# --------------------------------
# 4. PERFORMANCE CATEGORY ANALYSIS
# --------------------------------

print("\n===== PERFORMANCE CATEGORY ANALYSIS =====")

label_analysis = df.groupby("performance_bucket_label")[
    "calculated_engagement_rate"
].agg(["count", "mean", "median", "min", "max", "std"])

print(label_analysis.round(2))

# --------------------------------
# 5. VISUALIZATION
# --------------------------------

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=df,
    x="performance_bucket_label",
    y="calculated_engagement_rate",
    order=["low", "medium", "high", "viral"]
)

plt.title("Engagement Rate by Performance Category")
plt.xlabel("Performance Category")
plt.ylabel("Calculated Engagement Rate (%)")

plt.tight_layout()
plt.show()

print("\nMachine learning experiments completed!")