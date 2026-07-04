from modules.loader import load_data
from modules.cleaner import clean_data

print("Loading dataset...")

df = load_data("data/netflix_titles.csv")

print("Cleaning dataset...")

clean_df = clean_data(df)

print()

print("Cleaning Successful!")

print()

print(f"Original Shape : {df.shape}")

print(f"Cleaned Shape  : {clean_df.shape}")

print()

print(clean_df.info())