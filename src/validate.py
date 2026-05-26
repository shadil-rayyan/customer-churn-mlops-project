import pandas as pd

df = pd.read_csv("data/raw/ingested.csv")

# schema checks
assert "Churn" in df.columns, "Target column missing"
assert df.shape[0] > 100, "Dataset too small"

missing = df.isnull().sum().sum()
print(f"Missing values: {missing}")

df.to_csv("data/validated.csv", index=False)

print("✔ Validation complete")