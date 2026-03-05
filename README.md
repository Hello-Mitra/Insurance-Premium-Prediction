# Insurance Premium Category Prediction System

A production-style **Machine Learning API + Web App** that predicts the
**insurance premium category** of a user based on demographic,
lifestyle, and financial attributes.

The project demonstrates how to take a trained ML model and deploy it as
a **scalable API service** with a **user-friendly frontend**, fully
containerized with Docker and deployable on a cloud server.

------------------------------------------------------------------------

# Architecture

User (Browser) ↓ Streamlit Frontend (UI) ↓ FastAPI Backend (REST API) ↓
Scikit‑Learn ML Model ↓ Docker Containers ↓ AWS EC2 Deployment

------------------------------------------------------------------------

# Features

• Machine Learning inference API using **FastAPI**\
• Interactive web interface built with **Streamlit**\
• Input validation using **Pydantic models**\
• Automatic feature engineering inside API layer\
• Confidence score + class probabilities returned by model\
• Fully **Dockerized microservice architecture**\
• **Docker Compose** for multi‑container orchestration\
• Deployable on **AWS EC2**\
• Environment configuration using **.env**

------------------------------------------------------------------------

# Tech Stack

### Backend

-   FastAPI
-   Pydantic
-   Scikit‑Learn
-   Pandas
-   Uvicorn

### Frontend

-   Streamlit
-   Requests

### DevOps

-   Docker
-   Docker Compose
-   AWS EC2

------------------------------------------------------------------------

# Project Structure

    insurance-premium-prediction
    │
    ├── backend
    │   ├── app.py
    │   │
    │   ├── model
    │   │   ├── model.pkl
    │   │   └── predict.py
    │   │
    │   ├── schema
    │   │   ├── user_input.py
    │   │   └── prediction_response.py
    │   │
    │   └── config
    │       └── city_tier.py
    │
    ├── frontend
    │   └── frontend.py
    │
    ├── requirements.backend.txt
    ├── requirements.frontend.txt
    │
    ├── Dockerfile.backend
    ├── Dockerfile.frontend
    ├── docker-compose.yml
    │
    ├── .env
    ├── .gitignore
    ├── .dockerignore
    │
    └── README.md

------------------------------------------------------------------------

# API Endpoint

### POST /predict

Predicts the insurance premium category.

Example Request:

``` json
{
  "age": 30,
  "weight": 65,
  "height": 1.7,
  "income_lpa": 10,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

Example Response:

``` json
{
  "predicted_category": "Medium",
  "confidence": 0.64,
  "class_probabilities": {
    "High": 0.24,
    "Low": 0.12,
    "Medium": 0.64
  }
}
```

------------------------------------------------------------------------

# Local Development

### Install dependencies

Backend

    pip install -r requirements.backend.txt

Frontend

    pip install -r requirements.frontend.txt

------------------------------------------------------------------------

### Run FastAPI

    uvicorn backend.app:app --reload --port 8001

API Docs:

    http://localhost:8001/docs

------------------------------------------------------------------------

### Run Streamlit

    streamlit run frontend/frontend.py

Open:

    http://localhost:8501

------------------------------------------------------------------------

# Docker Deployment

Build images:

    docker build -t insurance-fastapi -f Dockerfile.backend .
    docker build -t insurance-streamlit -f Dockerfile.frontend .

Run containers:

    docker compose up -d

Services:

FastAPI API

    http://localhost:8001/docs

Streamlit UI

    http://localhost:8501

------------------------------------------------------------------------

# AWS Deployment

1.  Launch an **EC2 instance**
2.  Install Docker & Docker Compose
3.  Clone this repository
4.  Run:

```{=html}
<!-- -->
```
    docker compose up -d

Access services using:

    http://EC2_PUBLIC_IP:8501

------------------------------------------------------------------------

# Environment Variables

Example `.env` file

    FASTAPI_HOST=0.0.0.0
    FASTAPI_PORT=8001
    MODEL_VERSION=1.0.0

    STREAMLIT_PORT=8501

    API_URL=http://fastapi:8001/predict

    MODEL_PATH=backend/model/model.pkl

------------------------------------------------------------------------

# Why This Project Matters

This project demonstrates several important **ML engineering skills**:

• Converting ML models into production APIs\
• Building frontend interfaces for ML systems\
• Containerizing applications with Docker\
• Orchestrating services with Docker Compose\
• Deploying ML services to cloud infrastructure

------------------------------------------------------------------------

# Future Improvements

• Add authentication to API\
• Add model monitoring & logging\
• Add CI/CD pipeline\
• Deploy with Nginx reverse proxy\
• Add model versioning via MLflow

------------------------------------------------------------------------

# Author

**Arijit Mitra**

Data Scientist \| Machine Learning Engineer
