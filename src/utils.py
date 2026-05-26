import yaml
import os
import random
import numpy as np

def load_params(path="params.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def set_seed(seed: int):
    random.seed(seed)
    np.random.seed(seed)