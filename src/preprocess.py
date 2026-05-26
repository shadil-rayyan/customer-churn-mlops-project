import pandas as pd
from sklearn.model_selection import train_test_split
from utils import load_params, set_seed
import os

os.makedirs("data/processed", exist_ok=True)

params = load_params()
set_seed(params["training"]["seed"])

df = pd.read_csv("data/validated.csv")

df = df.dropna()

train, test = train_test_split(
    df,
    test_size=params["data"]["test_size"],
    random_state=params["training"]["seed"]
)

train.to_csv("data/processed/train.csv", index=False)
test.to_csv("data/processed/test.csv", index=False)

print("✔ Preprocessing complete")