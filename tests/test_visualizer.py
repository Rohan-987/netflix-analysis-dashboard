from modules.loader import load_data
from modules.cleaner import clean_data
from modules.visualizer import *

print("Loading dataset...")

df = load_data("data/netflix_titles.csv")

df = clean_data(df)

print("Generating charts...")

plot_movie_tv_distribution(df)
plot_top_countries(df)
plot_top_ratings(df)
plot_top_genres(df)
plot_content_added(df)

print()

print("All charts generated successfully!")