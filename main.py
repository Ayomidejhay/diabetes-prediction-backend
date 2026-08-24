from fastapi import FastAPI, HTTPException
from fastapi.openapi.utils import get_openapi
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import joblib
import numpy as np
from typing import List
import uvicorn

# ------------------------------
# Load Model
# ------------------------------
try:
    model = joblib.load('diabetes_logistic_regression_model.pkl')
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# ------------------------------
# App Config
# ------------------------------
app = FastAPI(
    title="Diabetes Prediction API",
    description="""
    ## Diabetes Prediction API
    A FastAPI backend for diabetes prediction using Logistic Regression.
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    servers=[
        {"url": "http://localhost:8000", "description": "Development server"},
        {"url": "https://your-production-domain.com", "description": "Production server"},
    ]
)

# ------------------------------
# CORS Middleware
# ------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In dev, allow all origins. In prod, specify your frontend URL.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------
# Models
# ------------------------------
class DiabetesInput(BaseModel):
    pregnancies: int = Field(..., ge=0, le=20)
    glucose: int = Field(..., ge=0, le=300)
    blood_pressure: int = Field(..., ge=0, le=200)
    skin_thickness: int = Field(..., ge=0, le=100)
    insulin: int = Field(..., ge=0, le=1000)
    bmi: float = Field(..., ge=0.0, le=100.0)
    diabetes_pedigree_function: float = Field(..., ge=0.0, le=3.0)
    age: int = Field(..., ge=0, le=120)

class PredictionResponse(BaseModel):
    prediction: int
    probability: float
    prediction_text: str

class BatchDiabetesInput(BaseModel):
    patients: List[DiabetesInput]

class BatchPredictionResponse(BaseModel):
    predictions: List[PredictionResponse]

# ------------------------------
# Routes
# ------------------------------
@app.get("/", tags=["health"])
async def root():
    return {
        "message": "Diabetes Prediction API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health", tags=["health"])
async def health_check():
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    return {"status": "healthy", "model_loaded": True}

@app.post("/predict", response_model=PredictionResponse, tags=["predictions"])
async def predict_diabetes(patient_data: DiabetesInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")

    input_data = np.array([
        patient_data.pregnancies,
        patient_data.glucose,
        patient_data.blood_pressure,
        patient_data.skin_thickness,
        patient_data.insulin,
        patient_data.bmi,
        patient_data.diabetes_pedigree_function,
        patient_data.age
    ]).reshape(1, -1)

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]
    prediction_text = "Person has diabetes" if prediction == 1 else "Person does not have diabetes"

    return PredictionResponse(
        prediction=int(prediction),
        probability=float(probability),
        prediction_text=prediction_text
    )

@app.post("/predict-batch", response_model=BatchPredictionResponse, tags=["predictions"])
async def predict_diabetes_batch(batch_data: BatchDiabetesInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")

    predictions = []
    for patient in batch_data.patients:
        input_data = np.array([
            patient.pregnancies,
            patient.glucose,
            patient.blood_pressure,
            patient.skin_thickness,
            patient.insulin,
            patient.bmi,
            patient.diabetes_pedigree_function,
            patient.age
        ]).reshape(1, -1)

        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]
        prediction_text = "Person has diabetes" if prediction == 1 else "Person does not have diabetes"

        predictions.append(PredictionResponse(
            prediction=int(prediction),
            probability=float(probability),
            prediction_text=prediction_text
        ))

    return BatchPredictionResponse(predictions=predictions)

@app.get("/model-info", tags=["model"])
async def get_model_info():
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    return {
        "model_type": "Logistic Regression",
        "features": [
            "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
            "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"
        ],
        "target": "Outcome (0: No Diabetes, 1: Diabetes)",
        "model_parameters": str(model.get_params())
    }

# ------------------------------
# Custom OpenAPI
# ------------------------------
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )

    openapi_schema["tags"] = [
        {"name": "predictions", "description": "Endpoints for predictions"},
        {"name": "health", "description": "Health check endpoints"},
        {"name": "model", "description": "Model information"},
    ]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

# ------------------------------
# Run App
# ------------------------------
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
