import pandas as pd


def clean_data(df):
    """
    Clean the Netflix dataset.
    """

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing title
    df = df.dropna(subset=["title"])

    # Convert date_added to datetime
    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

    # Reset index
    df = df.reset_index(drop=True)

    return df