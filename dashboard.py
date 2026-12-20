
import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="SocialSense - Instagram Analytics",
    page_icon="📊",
    layout="wide"
)

# -----------------------------------
# 2. LOAD DATASET
# -----------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv("data/cleaned_instagram_data.csv")
    data["post_datetime"] = pd.to_datetime(
        data["post_datetime"], errors="coerce"
    )
    return data

df = load_data()

# -----------------------------------
# 3. DASHBOARD TITLE
# -----------------------------------

st.title("📊 SocialSense")
st.subheader("Social Media Analytics and Engagement Insights")

st.markdown(
    "Explore Instagram post performance, engagement metrics, "
    "content categories and posting patterns."
)

st.divider()

# -----------------------------------
# 4. SIDEBAR FILTERS
# -----------------------------------

st.sidebar.header("Dashboard Filters")

account_options = sorted(df["account_type"].dropna().unique())
selected_accounts = st.sidebar.multiselect(
    "Account Type",
    account_options,
    default=account_options
)

media_options = sorted(df["media_type"].dropna().unique())
selected_media = st.sidebar.multiselect(
    "Media Type",
    media_options,
    default=media_options
)

category_options = sorted(df["content_category"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Content Category",
    category_options,
    default=category_options
)

# Apply filters
filtered_df = df[
    (df["account_type"].isin(selected_accounts)) &
    (df["media_type"].isin(selected_media)) &
    (df["content_category"].isin(selected_categories))
].copy()

# -----------------------------------
# 5. KPI METRICS
# -----------------------------------

st.header("Key Performance Indicators")

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

total_posts = len(filtered_df)
average_likes = filtered_df["likes"].mean()
average_comments = filtered_df["comments"].mean()
average_engagement = filtered_df[
    "calculated_engagement_rate"
].mean()
total_reach = filtered_df["reach"].sum()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Posts", f"{total_posts:,}")
col2.metric("Average Likes", f"{average_likes:,.0f}")
col3.metric("Average Comments", f"{average_comments:,.1f}")
col4.metric("Avg Engagement Rate", f"{average_engagement:.2f}%")
col5.metric("Total Reach", f"{total_reach:,}")

st.divider()

# -----------------------------------
# 6. MEDIA TYPE ANALYSIS
# -----------------------------------

st.header("Media Type Performance")

media_analysis = filtered_df.groupby("media_type").agg(
    total_posts=("post_id", "count"),
    average_likes=("likes", "mean"),
    average_engagement=(
        "calculated_engagement_rate", "mean"
    )
).reset_index()

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        media_analysis,
        x="media_type",
        y="total_posts",
        title="Posts by Media Type",
        color="media_type",
        text_auto=True
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        media_analysis,
        x="media_type",
        y="average_engagement",
        title="Average Engagement by Media Type",
        color="media_type",
        text_auto=".2f"
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------------
# 7. CONTENT CATEGORY ANALYSIS
# -----------------------------------

st.header("Content Category Analysis")

category_analysis = filtered_df.groupby(
    "content_category"
)["calculated_engagement_rate"].mean().reset_index()

category_analysis = category_analysis.sort_values(
    "calculated_engagement_rate", ascending=False
)

fig = px.bar(
    category_analysis,
    x="content_category",
    y="calculated_engagement_rate",
    title="Average Engagement Rate by Content Category",
    color="calculated_engagement_rate",
    text_auto=".2f"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------------
# 8. DAILY ENGAGEMENT ANALYSIS
# -----------------------------------

st.header("Day-wise Engagement Analysis")

day_order = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

day_analysis = filtered_df.groupby(
    "day_of_week"
)["calculated_engagement_rate"].mean().reindex(
    day_order
).dropna().reset_index()

fig = px.line(
    day_analysis,
    x="day_of_week",
    y="calculated_engagement_rate",
    markers=True,
    title="Average Engagement Rate by Day"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------------
# 9. POSTING HOUR ANALYSIS
# -----------------------------------

st.header("Posting Time Analysis")

hour_analysis = filtered_df.groupby(
    "post_hour"
)["calculated_engagement_rate"].mean().reset_index()

fig = px.bar(
    hour_analysis,
    x="post_hour",
    y="calculated_engagement_rate",
    title="Average Engagement Rate by Posting Hour",
    labels={
        "post_hour": "Posting Hour",
        "calculated_engagement_rate": "Engagement Rate (%)"
    }
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------------
# 10. PERFORMANCE CATEGORY ANALYSIS
# -----------------------------------

st.header("Performance Category Analysis")

performance_analysis = filtered_df.groupby(
    "performance_bucket_label"
).agg(
    total_posts=("post_id", "count"),
    average_engagement=(
        "calculated_engagement_rate", "mean"
    )
).reindex(["low", "medium", "high", "viral"]).dropna(
).reset_index()

col1, col2 = st.columns(2)

with col1:
    fig = px.pie(
        performance_analysis,
        names="performance_bucket_label",
        values="total_posts",
        title="Post Distribution by Performance Category"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        performance_analysis,
        x="performance_bucket_label",
        y="average_engagement",
        title="Average Engagement by Performance Category",
        color="performance_bucket_label",
        text_auto=".2f"
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------------
# 11. RAW DATA VIEW
# -----------------------------------

st.header("Instagram Post Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# -----------------------------------
# 12. DOWNLOAD FILTERED DATA
# -----------------------------------

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Data",
    data=csv_data,
    file_name="socialsense_filtered_data.csv",
    mime="text/csv"
)

st.caption(
    "SocialSense | Instagram Analytics Project | "
    "Insights are based on the selected Kaggle dataset."
)
