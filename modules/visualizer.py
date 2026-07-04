import matplotlib.pyplot as plt


def plot_movie_tv_distribution(df):

    counts = df["type"].value_counts()

    plt.figure(figsize=(6,4))
    counts.plot(kind="bar")

    plt.title("Movies vs TV Shows")
    plt.xlabel("Type")
    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig("charts/movie_tv_distribution.png")

    plt.close()


def plot_top_countries(df):

    countries = df["country"].value_counts().head(10)

    plt.figure(figsize=(8,5))
    countries.plot(kind="bar")

    plt.title("Top 10 Countries")

    plt.tight_layout()

    plt.savefig("charts/top_countries.png")

    plt.close()


def plot_top_ratings(df):

    ratings = df["rating"].value_counts().head(10)

    plt.figure(figsize=(8,5))
    ratings.plot(kind="bar")

    plt.title("Top Ratings")

    plt.tight_layout()

    plt.savefig("charts/top_ratings.png")

    plt.close()


def plot_top_genres(df):

    genres = df["listed_in"].value_counts().head(10)

    plt.figure(figsize=(10,5))
    genres.plot(kind="bar")

    plt.title("Top Genres")

    plt.tight_layout()

    plt.savefig("charts/top_genres.png")

    plt.close()


def plot_content_added(df):

    yearly = (
        df["date_added"]
        .dt.year
        .value_counts()
        .sort_index()
    )

    plt.figure(figsize=(8,5))

    yearly.plot(kind="line", marker="o")

    plt.title("Content Added Per Year")

    plt.xlabel("Year")

    plt.ylabel("Titles Added")

    plt.tight_layout()

    plt.savefig("charts/content_added.png")

    plt.close()