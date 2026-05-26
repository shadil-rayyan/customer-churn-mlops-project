import pandas as pd
import joblib
import json

from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

test = pd.read_csv("data/processed/test.csv")

test = test.drop("customerID", axis=1)

for col in test.select_dtypes(include="object").columns:
    le = LabelEncoder()
    test[col] = le.fit_transform(test[col])

X_test = test.drop("Churn", axis=1)
y_test = test["Churn"]

model = joblib.load("models/model.pkl")

preds = model.predict(X_test)

accuracy = accuracy_score(y_test, preds)

metrics = {
    "accuracy": accuracy
}

with open("metrics.json", "w") as f:
    json.dump(metrics, f, indent=4)

print(metrics)