from modules.loader import load_data

df = load_data("data/netflix_titles.csv")

print("Dataset loaded successfully!")
print()

print(df.head())
print()
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")