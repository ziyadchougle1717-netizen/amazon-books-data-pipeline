import pandas as pd


file_path = "data/raw/bestsellers with categories.csv"

df = pd.read_csv(file_path)

print("Raw data loaded:", df.shape)


df.columns = (
    df.columns
    .str.lower()
    .str.replace(" ", "_")
)

print("\nColumns after standardization:")
print(df.columns.tolist())




missing_values = df.isnull().sum()

print("\nMissing values:")
print(missing_values)

if missing_values.sum() > 0:
    raise ValueError("Data quality check failed: Missing values found.")




duplicate_count = df.duplicated().sum()

print("\nDuplicate rows:", duplicate_count)

if duplicate_count > 0:
    print("Removing duplicate rows...")
    df = df.drop_duplicates()




df["name"] = df["name"].str.strip()
df["author"] = df["author"].str.strip()
df["genre"] = df["genre"].str.strip()




invalid_ratings = (~df["user_rating"].between(0, 5)).sum()
invalid_reviews = (df["reviews"] < 0).sum()
invalid_prices = (df["price"] < 0).sum()
invalid_years = (~df["year"].between(2009, 2019)).sum()

print("\nData quality validation:")

print("Invalid ratings:", invalid_ratings)
print("Invalid reviews:", invalid_reviews)
print("Invalid prices:", invalid_prices)
print("Invalid years:", invalid_years)


if (
    invalid_ratings > 0
    or invalid_reviews > 0
    or invalid_prices > 0
    or invalid_years > 0
):
    raise ValueError("Data quality check failed: Invalid values found.")




if df["name"].str.len().eq(0).any():
    raise ValueError("Data quality check failed: Empty book names found.")

if df["author"].str.len().eq(0).any():
    raise ValueError("Data quality check failed: Empty authors found.")




output_path = "data/processed/books_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nTransformation completed successfully!")
print("Final shape:", df.shape)
print("Saved to:", output_path)