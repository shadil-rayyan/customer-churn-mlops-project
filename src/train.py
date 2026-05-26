import pandas as pd
import joblib
import json
import os

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

os.makedirs("models", exist_ok=True)

train = pd.read_csv("data/processed/train.csv")

train = train.drop("customerID", axis=1)

encoders = {}

for col in train.select_dtypes(include="object").columns:
    le = LabelEncoder()
    train[col] = le.fit_transform(train[col])
    encoders[col] = le

X = train.drop("Churn", axis=1)
y = train["Churn"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "models/model.pkl")

print("Training complete")