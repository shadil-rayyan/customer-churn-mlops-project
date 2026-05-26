import pandas as pd
import joblib
import json
import time
import numpy as np

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

start = time.time()

test = pd.read_csv("data/features/test.csv")

X = test.drop("Churn", axis=1)
y = test["Churn"]

model = joblib.load("models/model.pkl")

preds = model.predict(X)

latency = (time.time() - start) * 1000  # ms

metrics = {
    "accuracy": accuracy_score(y, preds),
    "precision": precision_score(y, preds, average="weighted"),
    "recall": recall_score(y, preds, average="weighted"),
    "f1_score": f1_score(y, preds, average="weighted"),
    "latency_ms": latency,
    "model_size_mb": round(len(open("models/model.pkl","rb").read()) / 1e6, 2)
}

with open("metrics.json", "w") as f:
    json.dump(metrics, f, indent=4)

print(metrics)