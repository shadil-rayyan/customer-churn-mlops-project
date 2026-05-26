import pandas as pd
import joblib
import json
from sklearn.metrics import accuracy_score, classification_report

test = pd.read_csv("data/features/test.csv")

X = test.drop("Churn", axis=1)
y = test["Churn"]

model = joblib.load("models/model.pkl")

preds = model.predict(X)

metrics = {
    "accuracy": accuracy_score(y, preds),
    "report": classification_report(y, preds, output_dict=True)
}

with open("metrics.json", "w") as f:
    json.dump(metrics, f, indent=4)

print("✔ Evaluation complete")
print("Accuracy:", metrics["accuracy"])