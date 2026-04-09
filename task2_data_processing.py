import pandas as pd
import os

# Step 1: Give the correct file path (change date if needed)
file_path = "data/trends_20260404.json"

# Step 2: Check if file exists
if not os.path.exists(file_path):
    print("JSON file not found. Please check the file name.")
    exit()

# Step 3: Load JSON data into pandas
df = pd.read_json(file_path)

print("Data loaded successfully!\n")

# Step 4: Check first few rows
print("Preview of data:")
print(df.head())

# Step 5: Check basic info
print("\nColumn details:")
print(df.info())

# Step 6: Remove missing values (if any)
df = df.dropna()

# Step 7: Remove duplicate posts based on post_id
df = df.drop_duplicates(subset=["post_id"])

# Step 8: Convert score and comments to integer
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Step 9: Sort by score (highest first)
df = df.sort_values(by="score", ascending=False)

# Step 10: Save cleaned data as CSV
output_path = "data/cleaned_trends.csv"
df.to_csv(output_path, index=False)

# Step 11: Final output
print("\nCleaning done!")
print("Total rows after cleaning:", len(df))
print("File saved at:", output_path)