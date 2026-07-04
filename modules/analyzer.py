def analyze_data(df):
    """
    Analyze the cleaned Netflix dataset.
    Returns a dictionary containing useful insights.
    """

    insights = {
        "Total Titles": len(df),
        "Movies": (df["type"] == "Movie").sum(),
        "TV Shows": (df["type"] == "TV Show").sum(),
        "Top 10 Countries": df["country"].value_counts().head(10),
        "Top 10 Ratings": df["rating"].value_counts().head(10),
        "Top 10 Genres": df["listed_in"].value_counts().head(10),
        "Content Added Per Year": (
            df["date_added"]
            .dt.year
            .value_counts()
            .sort_index()
        )
    }

    return insights