import joblib
import os

os.makedirs("artifacts", exist_ok=True)

model = joblib.load("models/model.pkl")

joblib.dump(model, "artifacts/final_model.pkl")

print("✔ Model packaged for deployment")