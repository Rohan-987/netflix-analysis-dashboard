from modules.loader import load_data
from modules.cleaner import clean_data
from modules.analyzer import analyze_data

print("Loading dataset...")

df = load_data("data/netflix_titles.csv")

print("Cleaning dataset...")

df = clean_data(df)

print("Analyzing dataset...")

results = analyze_data(df)

print()

for key, value in results.items():

    print("=" * 60)

    print(key)

    print("=" * 60)

    print(value)

    print()