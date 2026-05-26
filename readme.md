# 🧠 Customer Churn Prediction (MLOps Project with DVC + Docker)

![Python](https://img.shields.io/badge/python-3.11-blue)
![DVC](https://img.shields.io/badge/DVC-pipeline-orange)
![Docker](https://img.shields.io/badge/docker-container-blue)
![MLflow](https://img.shields.io/badge/ML-Ready-lightgrey)
![Status](https://img.shields.io/badge/status-learning%20project-green)

A production-style Machine Learning project demonstrating an end-to-end MLOps pipeline for customer churn prediction using **DVC for data versioning**, **Docker for reproducibility**, and modular Python training pipelines.

---

## 🚀 Project Overview

This project implements a complete ML lifecycle:

- Data ingestion and validation
- Feature engineering
- Model training and evaluation
- Experiment tracking (DVC pipeline)
- Reproducible execution using Docker
- Structured ML project architecture

The goal is to simulate a **real-world production ML system** rather than a notebook-based workflow.

---

## 🏗️ Project Structure

```

.
├── data/                 # Raw, processed, and feature datasets (DVC tracked)
├── src/                  # Modular ML pipeline code
│   ├── ingest.py
│   ├── preprocess.py
│   ├── features.py
│   ├── train.py
│   ├── evaluate.py
│   └── utils.py
├── models/              # Trained ML models
├── artifacts/           # Final packaged outputs
├── dvc.yaml             # DVC pipeline definition
├── dvc.lock             # Locked pipeline stages
├── params.yaml          # Hyperparameters configuration
├── metrics.json         # Model evaluation metrics
├── Dockerfile           # Reproducible runtime environment
├── requirements.txt     # Python dependencies
└── README.md

````

---

## ⚙️ Tech Stack

- Python 3.11
- Scikit-learn
- Pandas, NumPy
- DVC (Data Version Control)
- Docker
- Git
- ML Pipeline architecture

---

## 🔁 ML Pipeline (DVC Workflow)

The pipeline stages are defined in `dvc.yaml`:

1. Data ingestion
2. Data preprocessing
3. Feature engineering
4. Model training
5. Model evaluation

Run full pipeline:

```bash
dvc repro
````

---

## 🐳 Docker Usage

### Build image

```bash
docker build -t customer-churn-dvc .
```

### Run training inside container

```bash

docker run --rm -it \
  -v ~/.dvc/cache:/root/.dvc/cache \
  -v $(pwd)/.dvc:/app/.dvc \
  -v $(pwd)/data:/app/data \
  customer-churn-dvc:latest \
  python src/train.py

```

### Run full pipeline

```bash
docker run --rm -it \
  -v ~/.dvc/cache:/root/.dvc/cache \
  -v $(pwd)/.dvc:/app/.dvc \
  -v $(pwd)/data:/app/data \
  customer-churn-dvc:latest \
  ```

---

## 📊 Model Performance

Metrics are stored in:

```
metrics.json
```

Example:

```json
{
  "accuracy": 0.87,
  "f1_score": 0.84,
  "roc_auc": 0.89
}
```

---

## 🔄 Reproducibility

This project ensures reproducibility via:

* DVC pipeline tracking
* Fixed dependency versions
* Dockerized environment
* Version-controlled datasets

---

## 🧪 How to Run Locally

```bash
python -m venv venv 
source venv/bin/activate (linux)
pip install -r requirements.txt
dvc repro
```

---

## 📦 Key MLOps Concepts Demonstrated

* Data versioning (DVC)
* Pipeline orchestration
* Reproducible ML environments
* Containerization (Docker)
* Modular ML code design
* Experiment tracking structure

---

## 🚧 Current Limitations

* No CI/CD pipeline yet
* No model deployment API (FastAPI missing)
* No cloud storage integration for DVC remote
* No automated testing suite (pytest missing)

---

## 🔮 Future Improvements

* [ ] Add FastAPI model serving layer
* [ ] Add CI/CD pipeline (GitHub Actions)
* [ ] Add cloud DVC remote (S3/GDrive)
* [ ] Add model monitoring system
* [ ] Add experiment tracking (MLflow)
* [ ] Add unit tests for pipeline stages
* [ ] Convert training into production API service

---

## 🧠 What This Project Demonstrates

This is not just a ML script.

It demonstrates:

> A production-style, reproducible ML system designed with MLOps principles.

---

## 👤 Author

Learning MLOps through end-to-end real-world pipeline design.

