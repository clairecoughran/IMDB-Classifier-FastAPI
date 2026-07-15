# Assignment 3 - FastAPI

# Description
This project provides a FastAPI-based backend that serves a sentiment analysis 
model trained on IMDB movie reviews. The model is loaded from `sentiment_model.pkl`, and the training examples are 
read from `IMDB Dataset.csv`.

## /root
Simple root endpoint to confirm the service is reachable. If everything is 
correct should display...

{
  "Hello": "World"
}


## /health
Verifys that the API is running. If everything is correct should display...

{
  "status": "ok"
}


## /predict
Takes a movie review as input and returns the predicted sentiment. The request 
body must include something like ...

{
  "review": "This movie was a masterpiece!"
}

A correct response should display something like...

{
  "sentiment": "positive"
}

An incorrect response would display...

{
  "detail": "Model is not loaded. Cannot make predictions."
}


## /predict_proba
Takes a movie review as input and returns the predicted sentiment along with 
its confidence score. The request body looks the same as /predict. A correct 
response should look like...

{
  "sentiment": "positive",
  "probability": 0.95
}

An incorrect one will display...

{
  "detail": "Model is not loaded. Cannot make predictions."
}


## /example
Returns a random review from the original IMDB training dataset 
(IMDB Dataset.csv). Useful for testing the prediction endpoints. A correct 
response will look like...

{
  "review": "I watched this with my kids and we all loved it."
}

An incorrect one will look like...

{
  "detail": "Row not found or CSV formatting issue on row. Try again."
}

# Structure 
├── .gitignore

├── Dockerfile

├── Makefile

├── README.md

├── main.py

├── requirements.txt

├── sentiment_model.pkl

└── IMDB Dataset.csv


# Instructions 
- Ensure Docker Desktop is installed and running
- Clone the Repository
- Navigate to project file in terminal
- Build the Docker image using 'make build'
- Run the Docker container using 'make run'


# Documentation
Once the server is running, the auto‑generated FastAPI documentation is available at:
http://localhost/docs

To use the endpoints on the /docs browser page click on the end point and then 
'Try it out'. Enter a review if required for endpoint and press execute. The 
response will be in response body under server response.  
