import pickle
from typing import Annotated, Literal
from model.predict import predict_output
from schema.user_input import UserInput
from fastapi import Body, FastAPI, Path, HTTPException
from fastapi.responses import JSONResponse
from schema.prediction_response import PredictionResponse
    
app = FastAPI(title="patients management system", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "Welcome to the Insurance Premium Prediction API"}

@app.get("/health")
def health_check():
    return {"status": "OK"}


@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: UserInput):
    try:
        user_input = [{
            'bmi' : data.bmi,
            'lifestyle_risk' : data.lifestyle_risk,
            'age_group' : data.age_group,   
            'city_tier' : data.city_tier,
            'income_lpa' : data.income_lpa,
            'occupation' : data.occupation
        }]
        
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content={"predicted_premium": prediction})
        
    except Exception as e:
        return JSONResponse(
        status_code=500,
        content={"detail": str(e)}
        )