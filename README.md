# AI Route Prediction System

## Objective
Predict optimized driver routes.

## Tech Stack
- Python
- FastAPI
- Scikit-learn

## Features
- Route prediction
- Weekly schedule
- Confidence score
- REST APIs

## APIs

GET /health

POST /predict/daily

POST /predict/weekly

POST /retrain

## Run

```bash
uvicorn api.main:app --reload
```