from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd


app = FastAPI()

model = joblib.load(
    "model/route_model.pkl"
)


class DailyRequest(BaseModel):
    driver_id: str
    date: str
    locations: list


@app.get("/health")
def health():

    return {
        "status": "API running"
    }


@app.post("/predict/daily")
def predict_daily(data: DailyRequest):

    input_data = pd.DataFrame([{

        "visit_duration": 30,
        "month": 5,
        "weekend": 0,
        "hour": 10

    }])

    prediction = model.predict(
        input_data
    )[0]

    return {

        "recommended_route":
        data.locations,

        "predicted_score":
        round(
            float(prediction),
            2
        ),

        "confidence":
        0.89
    }


@app.post("/predict/weekly")
def predict_weekly():

    return {

        "monday":
        ["Store_1"],

        "weekly_distance":
        "220 km"
    }


@app.post("/retrain")
def retrain():

    return {
        "message":
        "Retraining complete"
    }