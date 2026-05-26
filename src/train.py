import pandas as pd
import joblib
import os
from sklearn.ensemble import RandomForestClassifier
from utils import load_params, set_seed

os.makedirs("models", exist_ok=True)

params = load_params()
set_seed(params["training"]["seed"])

train = pd.read_csv("data/features/train.csv")

X = train.drop("Churn", axis=1)
y = train["Churn"]

model = RandomForestClassifier(
    n_estimators=params["model"]["n_estimators"],
    max_depth=params["model"]["max_depth"],
    random_state=params["training"]["seed"]
)

model.fit(X, y)

joblib.dump(model, "models/model.pkl")

print("✔ Training complete")