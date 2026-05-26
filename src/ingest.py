import pandas as pd
import os

os.makedirs("data/raw", exist_ok=True)

df = pd.read_csv("data/raw.csv")

# basic cleanup
df.columns = df.columns.str.strip()

df.to_csv("data/raw/ingested.csv", index=False)

print("✔ Ingestion complete")