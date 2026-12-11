from fastapi import FastAPI
from joblib import load
import pandas as pd
import numpy as np

app = FastAPI()

# Load models
import os
# Option B: Absolute path (safer)
model_path = Path(__file__).parent / "saved_models/hotel_model.joblib"
model_paths = Path(__file__).parent / "saved_models/car_model.joblib"
hotel_model = load(model_path)
car_model = load(model_paths)


# Mock feature names (replace with actual)
HOTEL_FEATURES = ["num_guests", "booking_length", "season"] 
CAR_FEATURES = ["mileage", "age", "engine_size"]

@app.post("/predict/hotel")
def predict_hotel(data: dict):
    df = pd.DataFrame({k: [data[k]] for k in HOTEL_FEATURES})
    prediction = hotel_model.predict(df)[0]
    return {"prediction": int(prediction)}

@app.post("/predict/car")
def predict_car(data: dict):
    df = pd.DataFrame({k: [data[k]] for k in CAR_FEATURES})
    prediction = car_model.predict(df)[0]
    return {"prediction": float(prediction)}