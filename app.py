import streamlit as st

from modules.loader import load_data
from modules.cleaner import clean_data
from modules.analyzer import analyze_data
from modules.dashboard import (
    movie_tv_chart,
    top_countries_chart,
    ratings_chart,
    release_year_chart,
    top_genres_chart,
)

# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Netflix Analytics Dashboard")

# ---------------------------------
# Sidebar - Dataset Upload
# ---------------------------------

st.sidebar.header("Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.sidebar.success("Custom dataset loaded!")
else:
    df = load_data("data/netflix_titles.csv")
    st.sidebar.info("Using default Netflix dataset")

df = clean_data(df)

# ---------------------------------
# Sidebar Filters
# ---------------------------------

st.sidebar.header("Filters")

content_type = st.sidebar.multiselect(
    "Content Type",
    options=sorted(df["type"].dropna().unique()),
    default=sorted(df["type"].dropna().unique())
)

country = st.sidebar.multiselect(
    "Country",
    options=sorted(df["country"].dropna().unique()),
    default=[]
)

rating = st.sidebar.multiselect(
    "Rating",
    options=sorted(df["rating"].dropna().unique()),
    default=[]
)

year_range = st.sidebar.slider(
    "Release Year",
    min_value=int(df["release_year"].min()),
    max_value=int(df["release_year"].max()),
    value=(
        int(df["release_year"].min()),
        int(df["release_year"].max())
    )
)

# ---------------------------------
# Apply Filters
# ---------------------------------

filtered_df = df.copy()

filtered_df = filtered_df[
    filtered_df["type"].isin(content_type)
]

if country:
    filtered_df = filtered_df[
        filtered_df["country"].isin(country)
    ]

if rating:
    filtered_df = filtered_df[
        filtered_df["rating"].isin(rating)
    ]

filtered_df = filtered_df[
    (filtered_df["release_year"] >= year_range[0]) &
    (filtered_df["release_year"] <= year_range[1])
]

# ---------------------------------
# Analyze Dataset
# ---------------------------------

results = analyze_data(filtered_df)

# ---------------------------------
# KPI Cards
# ---------------------------------

st.header("📊 Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Titles", results["Total Titles"])
col2.metric("Movies", results["Movies"])
col3.metric("TV Shows", results["TV Shows"])

st.divider()

# ---------------------------------
# Charts
# ---------------------------------

left, right = st.columns(2)

with left:
    st.plotly_chart(
        movie_tv_chart(filtered_df),
        use_container_width=True
    )

with right:
    st.plotly_chart(
        top_countries_chart(filtered_df),
        use_container_width=True
    )

left, right = st.columns(2)

with left:
    st.plotly_chart(
        ratings_chart(filtered_df),
        use_container_width=True
    )

with right:
    st.plotly_chart(
        top_genres_chart(filtered_df),
        use_container_width=True
    )

st.plotly_chart(
    release_year_chart(filtered_df),
    use_container_width=True
)

st.divider()

# ---------------------------------
# Dataset Preview
# ---------------------------------

st.header("📄 Dataset Preview")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ---------------------------------
# Download Dataset
# ---------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv,
    file_name="filtered_netflix_data.csv",
    mime="text/csv"
)

st.divider()

# ---------------------------------
# Dataset Summary
# ---------------------------------

st.header("📈 Dataset Summary")

st.write(filtered_df.describe(include="all"))