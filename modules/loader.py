import pandas as pd


def load_data(file_path):
    """
    Load the Netflix dataset.

    Parameters:
        file_path (str): Path to the CSV file.

    Returns:
        pandas.DataFrame
    """

    df = pd.read_csv(file_path)

    return df