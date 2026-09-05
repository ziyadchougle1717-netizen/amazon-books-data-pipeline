import pandas as pd

# Load raw data
file_path = "data/raw/bestsellers with categories.csv"
df = pd.read_csv(file_path)

print("Raw data loaded:", df.shape)


# -------------------------
# 1. Standardize column names
# -------------------------

df.columns = (
    df.columns
    .str.lower()
    .str.replace(" ", "_")
)

print("\nNew columns:")
print(df.columns.tolist())


# -------------------------
# 2. Remove duplicate rows
# -------------------------

df = df.drop_duplicates()


# -------------------------
# 3. Validate numeric values
# -------------------------

df = df[
    (df["user_rating"].between(0, 5)) &
    (df["reviews"] >= 0) &
    (df["price"] >= 0) &
    (df["year"].between(2009, 2019))
]


# -------------------------
# 4. Clean text columns
# -------------------------

df["name"] = df["name"].str.strip()
df["author"] = df["author"].str.strip()
df["genre"] = df["genre"].str.strip()


# -------------------------
# 5. Save processed data
# -------------------------

output_path = "data/processed/books_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nTransformation completed!")
print("Final shape:", df.shape)
print("Saved to:", output_path)