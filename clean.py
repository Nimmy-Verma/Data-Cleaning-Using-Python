import pandas as pd

df = pd.read_csv("practice_structural_reference.csv")

# print(df)
print(df.head())
print(df.columns)
df.info()
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.dtypes)
# print(df.dtypes)
print(df.describe())
print(df.head(10))
print(df[["family", "design_tier"]])
print(df["headroom_ratio"])
df = df.rename(columns={
    "num_starts": "number_of_starts"
})

print(df.columns)
# df.to_csv("cleaned_dataset.csv", index=False)
print(df["family"].unique())
print(df["family"].value_counts())
print(df.describe())
print("Dataset Shape:", df.shape)

print("Missing Values:")
print(df.isnull().sum())

print("Duplicate Rows:")
print(df.duplicated().sum())

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("Dataset saved successfully!")