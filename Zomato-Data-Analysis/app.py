import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

# ----------------------------------------------------------------------------
# Page config
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="Zomato Restaurant Analysis",
    page_icon="🍽️",
    layout="wide",
)

# ----------------------------------------------------------------------------
# Data loading & cleaning
# ----------------------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/Zomato-data.csv")

    def clean_rate(value):
        value = str(value).strip()
        if value in ("NEW", "-", "nan"):
            return np.nan
        value = value.split("/")[0].strip()
        try:
            return float(value)
        except ValueError:
            return np.nan

    df["rating"] = df["rate"].apply(clean_rate)
    df = df.rename(
        columns={
            "approx_cost(for two people)": "cost_for_two",
            "listed_in(type)": "restaurant_type",
        }
    )
    df = df.drop_duplicates()
    return df


df = load_data()

# ----------------------------------------------------------------------------
# Sidebar filters
# ----------------------------------------------------------------------------
st.sidebar.header("🔎 Filters")

types = sorted(df["restaurant_type"].dropna().unique().tolist())
selected_types = st.sidebar.multiselect("Restaurant type", types, default=types)

online_order = st.sidebar.multiselect(
    "Online order available", options=["Yes", "No"], default=["Yes", "No"]
)
book_table = st.sidebar.multiselect(
    "Table booking available", options=["Yes", "No"], default=["Yes", "No"]
)

min_cost, max_cost = int(df["cost_for_two"].min()), int(df["cost_for_two"].max())
cost_range = st.sidebar.slider(
    "Cost for two", min_value=min_cost, max_value=max_cost, value=(min_cost, max_cost)
)

min_rating, max_rating = float(df["rating"].min()), float(df["rating"].max())
rating_range = st.sidebar.slider(
    "Rating",
    min_value=round(min_rating, 1),
    max_value=round(max_rating, 1),
    value=(round(min_rating, 1), round(max_rating, 1)),
    step=0.1,
)

filtered = df[
    df["restaurant_type"].isin(selected_types)
    & df["online_order"].isin(online_order)
    & df["book_table"].isin(book_table)
    & df["cost_for_two"].between(cost_range[0], cost_range[1])
    & df["rating"].between(rating_range[0], rating_range[1])
]

st.sidebar.markdown("---")
st.sidebar.caption(f"Showing **{len(filtered)}** of **{len(df)}** restaurants")

# ----------------------------------------------------------------------------
# Header
# ----------------------------------------------------------------------------
st.title("🍽️ Zomato Restaurant Data Analysis")
st.markdown(
    "Interactive dashboard exploring restaurant ratings, cost, popularity, "
    "and service features from the Zomato dataset. Use the filters on the left "
    "to slice the data."
)

if filtered.empty:
    st.warning("No restaurants match the current filters. Try widening your selection.")
    st.stop()

# ----------------------------------------------------------------------------
# KPI row
# ----------------------------------------------------------------------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Restaurants", f"{len(filtered):,}")
col2.metric("Avg. Rating", f"{filtered['rating'].mean():.2f} ★")
col3.metric("Avg. Cost for Two", f"₹{filtered['cost_for_two'].mean():.0f}")
col4.metric("Avg. Votes", f"{filtered['votes'].mean():.0f}")

st.markdown("---")

# ----------------------------------------------------------------------------
# Row 1: Rating distribution + Restaurant type breakdown
# ----------------------------------------------------------------------------
c1, c2 = st.columns(2)

with c1:
    st.subheader("Rating Distribution")
    fig = px.histogram(
        filtered, x="rating", nbins=15, color_discrete_sequence=["#e23744"]
    )
    fig.update_layout(xaxis_title="Rating (out of 5)", yaxis_title="Number of Restaurants")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("Restaurants by Type")
    type_counts = filtered["restaurant_type"].value_counts().reset_index()
    type_counts.columns = ["restaurant_type", "count"]
    fig = px.bar(
        type_counts,
        x="count",
        y="restaurant_type",
        orientation="h",
        color="count",
        color_continuous_scale="Reds",
    )
    fig.update_layout(xaxis_title="Count", yaxis_title="Restaurant Type", showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------------------------
# Row 2: Online order vs rating + Book table vs rating
# ----------------------------------------------------------------------------
c3, c4 = st.columns(2)

with c3:
    st.subheader("Rating by Online Order")
    fig = px.box(
        filtered,
        x="online_order",
        y="rating",
        color="online_order",
        color_discrete_sequence=["#c0c0c0", "#e23744"],
    )
    fig.update_layout(xaxis_title="Online Order Available", yaxis_title="Rating", showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

with c4:
    st.subheader("Rating by Table Booking")
    fig = px.box(
        filtered,
        x="book_table",
        y="rating",
        color="book_table",
        color_discrete_sequence=["#c0c0c0", "#e23744"],
    )
    fig.update_layout(xaxis_title="Table Booking Available", yaxis_title="Rating", showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------------------------
# Row 3: Votes vs Rating scatter
# ----------------------------------------------------------------------------
st.subheader("Votes vs Rating")
fig = px.scatter(
    filtered,
    x="votes",
    y="rating",
    color="restaurant_type",
    hover_name="name",
    size="cost_for_two",
    size_max=20,
)
fig.update_layout(xaxis_title="Number of Votes", yaxis_title="Rating")
st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------------------------
# Row 4: Top rated & most voted tables
# ----------------------------------------------------------------------------
c5, c6 = st.columns(2)

with c5:
    st.subheader("🏆 Top 10 by Rating")
    top_rated = (
        filtered.sort_values(["rating", "votes"], ascending=[False, False])
        .drop_duplicates(subset="name")
        .head(10)[["name", "rating", "votes", "cost_for_two", "restaurant_type"]]
        .reset_index(drop=True)
    )
    st.dataframe(top_rated, use_container_width=True, hide_index=True)

with c6:
    st.subheader("🔥 Top 10 Most Voted")
    most_voted = (
        filtered.sort_values("votes", ascending=False)
        .drop_duplicates(subset="name")
        .head(10)[["name", "votes", "rating", "cost_for_two", "restaurant_type"]]
        .reset_index(drop=True)
    )
    st.dataframe(most_voted, use_container_width=True, hide_index=True)

# ----------------------------------------------------------------------------
# Row 5: Correlation heatmap
# ----------------------------------------------------------------------------
st.subheader("Correlation Between Numeric Features")
corr = filtered[["rating", "votes", "cost_for_two"]].corr()
fig = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="Reds",
    zmin=-1,
    zmax=1,
    aspect="auto",
)
st.plotly_chart(fig, use_container_width=True)

# ----------------------------------------------------------------------------
# Raw data
# ----------------------------------------------------------------------------
with st.expander("📄 View filtered raw data"):
    st.dataframe(filtered, use_container_width=True, hide_index=True)

st.markdown("---")
st.caption("Built with Streamlit • Data source: Zomato restaurant listings")
