import pandas as pd

file_path = "data/cleaned_trends.csv"

df = pd.read_csv(file_path)

print("Data loaded successfully!\n")

print("Preview of data:")
print(df.head())

avg_score = df["score"].mean()
print("\nAverage Score:", round(avg_score, 2))

max_score = df["score"].max()
min_score = df["score"].min()

print("Highest Score:", max_score)
print("Lowest Score:", min_score)

category_counts = df["subreddit"].value_counts()
print("\nPosts per category:")
print(category_counts)

avg_comments = df.groupby("subreddit")["num_comments"].mean()
print("\nAverage comments per category:")
print(avg_comments)

top_posts = df.sort_values(by="score", ascending=False).head(5)

print("\nTop 5 posts:")
print(top_posts[["title", "score", "subreddit"]])