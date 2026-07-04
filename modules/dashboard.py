import plotly.express as px


def movie_tv_chart(df):
    counts = df["type"].value_counts()

    fig = px.bar(
        x=counts.index,
        y=counts.values,
        title="Movies vs TV Shows",
        labels={"x": "Content Type", "y": "Count"},
        color_discrete_sequence=["#E50914"],
        template="plotly_dark"
    )

    return fig


def top_countries_chart(df):
    countries = df["country"].value_counts().head(10)

    fig = px.bar(
        x=countries.values,
        y=countries.index,
        orientation="h",
        title="Top 10 Countries",
        color_discrete_sequence=["#E50914"],
        template="plotly_dark"
    )

    return fig


def ratings_chart(df):
    ratings = df["rating"].value_counts()

    fig = px.pie(
        values=ratings.values,
        names=ratings.index,
        title="Rating Distribution",
        template="plotly_dark"
    )

    return fig


def release_year_chart(df):
    yearly = df["release_year"].value_counts().sort_index()

    fig = px.line(
        x=yearly.index,
        y=yearly.values,
        title="Titles Released by Year",
        labels={"x": "Release Year", "y": "Titles"},
        template="plotly_dark"
    )

    fig.update_traces(
        line_color="#E50914",
        marker_color="#E50914"
    )

    return fig


def top_genres_chart(df):
    genres = df["listed_in"].value_counts().head(10)

    fig = px.bar(
        x=genres.values,
        y=genres.index,
        orientation="h",
        title="Top Genres",
        color_discrete_sequence=["#E50914"],
        template="plotly_dark"
    )

    return fig