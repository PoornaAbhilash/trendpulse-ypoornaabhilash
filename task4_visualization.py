import pandas as pd
import matplotlib.pyplot as plt

file_path = "data/cleaned_trends.csv"
df = pd.read_csv(file_path)
print("Data loaded successfully!")

category_counts = df["subreddit"].value_counts()

plt.figure()
category_counts.plot(kind="bar")
plt.title("Number of Posts per Category")
plt.xlabel("Category")
plt.ylabel("Number of Posts")
plt.show()

avg_score = df.groupby("subreddit")["score"].mean()

plt.figure()
avg_score.plot(kind="bar")
plt.title("Average Score per Category")
plt.xlabel("Category")
plt.ylabel("Average Score")
plt.show()

plt.figure()
plt.hist(df["score"])
plt.title("Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()

avg_comments = df.groupby("subreddit")["num_comments"].mean()

plt.figure()
avg_comments.plot(kind="bar")
plt.title("Average Comments per Category")
plt.xlabel("Category")
plt.ylabel("Comments")
plt.show()