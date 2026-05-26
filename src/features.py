import pandas as pd
from sklearn.preprocessing import LabelEncoder
import os

os.makedirs("data/features", exist_ok=True)

def transform(df):
    df = df.copy()

    if "customerID" in df.columns:
        df = df.drop("customerID", axis=1)

    for col in df.select_dtypes(include="object").columns:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])

    return df

train = pd.read_csv("data/processed/train.csv")
test = pd.read_csv("data/processed/test.csv")

train = transform(train)
test = transform(test)

train.to_csv("data/features/train.csv", index=False)
test.to_csv("data/features/test.csv", index=False)

print("✔ Feature engineering complete")