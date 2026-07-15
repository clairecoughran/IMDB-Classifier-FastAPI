import joblib      # used for loading/saving machine‑learning models.
import numpy as np
import csv
import random
from sklearn.feature_extraction.text import TfidfVectorizer 
from fastapi import FastAPI, HTTPException, status
# FastAPI: framework for building APIs.
# HTTPException: used to raise API errors.
# status: provides HTTP status codes.
from pydantic import BaseModel, Field   # defines request/response schemas with validation.
from typing import List   # for defining lists inside Pydantic models.

# Create the FastAPI application instance
app = FastAPI(title="IMDB Movie Review Classifier API",)

try:
    # Attempts to load the saved model file
    model = joblib.load('sentiment_model.pkl')  
    print("Sentiment model loaded successfully.")
except FileNotFoundError:
    # If the model file is missing, warn the user
    print("Error: Model file 'sentiment_model.pkl' not found.")
    print("Please obtain the model file.")
    model = None    # Set model to None so prediction endpoints can detect failure.

# Define the input schema for prediction requests
class PredictionInput(BaseModel):
    # Expects a JSON body containing a list of numerical features
    review: str

# Startup event: runs once when the API boots
@app.on_event("startup")
def startup_event():
    # Checks if the model was loaded correctly. If not, it prints a persistent warning.
    if model is None:
        print("WARNING: Model is not loaded. Prediction endpoints will not work.")


@app.get("/")
def read_root():
    return {"Hello": "World"}

    
# Health check endpoint
@app.get("/health")
def health_check():
    # Confirm that the API is running.
    return {"status": "ok"}


# Prediction endpoint (binary output)
@app.post("/predict")
def predict(input_data: PredictionInput):
    # Takes a text input and returns the predicted sentiment, a binary prediction (0 or 1).
    if model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded. Cannot make predictions.")
        
    prediction = model.predict([input_data.review])[0]
        
    return {"sentiment": prediction}


# Prediction endpoint with probability output
@app.post("/predict_proba")
def predict_with_probability(input_data: PredictionInput):
    # Takes a text input and returns the predicted sentiment along with its confidence score
    if model is None:
        # Same model‑not‑loaded guard as above.
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded. Cannot make predictions.")
   
    prediction = model.predict([input_data.review])[0]

    if prediction == 'positive': pred=1
    else: pred = 0
    
    probabilities = model.predict_proba([input_data.review])
    prob_prediction = probabilities[0][pred]
    
    return {"sentiment": prediction, "probability": prob_prediction}
    

@app.get("/example")
def train_example():
    target = random.randint(1, 50000)

    with open("IMDB Dataset.csv", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        
        for i, row in enumerate(reader, start=1):
            if not row: continue  # skip empty rows
                
            if i == target: return {"review": row[0]}
                
    raise HTTPException(
        status_code=500,
        detail="Row not found or CSV formatting issue on row. Try again.")