from fastapi import FastAPI, HTTPException
from fastapi.openapi.utils import get_openapi
from pydantic import BaseModel, Field
import joblib
import numpy as np
from typing import List
import uvicorn



try:
    model = joblib.load('diabetes_logistic_regression_model.pkl')
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None



app = FastAPI(
    title="Diabetes Prediction API",
    description="""
    ## Diabetes Prediction API
    
    A comprehensive FastAPI backend for diabetes prediction using a trained logistic regression model.
    
    ### Features
    - **Single Patient Prediction**: Predict diabetes risk for individual patients
    - **Batch Prediction**: Process multiple patients at once
    - **Health Monitoring**: Check API and model status
    - **Model Information**: Get detailed model specifications
    
    ### Model Details
    - **Algorithm**: Logistic Regression
    - **Dataset**: Pima Indians Diabetes Database
    - **Accuracy**: ~79.7% on test set
    - **Features**: 8 health parameters
    
    ### Medical Disclaimer
    ⚠️ **This API is for educational and research purposes only.**
    Do not use for actual medical diagnosis without proper clinical validation.
    """,
    version="1.0.0",
    contact={
        "name": "Diabetes Prediction API Support",
        "email": "support@example.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    servers=[
        {"url": "http://localhost:8000", "description": "Development server"},
        {"url": "https://your-production-domain.com", "description": "Production server"},
    ],
    tags=[
        {
            "name": "predictions",
            "description": "Operations for diabetes prediction",
        },
        {
            "name": "health",
            "description": "Health check and monitoring endpoints",
        },
        {
            "name": "model",
            "description": "Model information and metadata",
        },
    ]
)


class DiabetesInput(BaseModel):
    """
    Patient health data for diabetes prediction
    
    All fields are required and have specific ranges for medical validity.
    """
    pregnancies: int = Field(
        ..., 
        ge=0, 
        le=20, 
        description="Number of pregnancies",
        example=1
    )
    glucose: int = Field(
        ..., 
        ge=0, 
        le=300, 
        description="Glucose level in mg/dL (fasting plasma glucose)",
        example=85
    )
    blood_pressure: int = Field(
        ..., 
        ge=0, 
        le=200, 
        description="Diastolic blood pressure in mm Hg",
        example=66
    )
    skin_thickness: int = Field(
        ..., 
        ge=0, 
        le=100, 
        description="Triceps skin fold thickness in mm",
        example=29
    )
    insulin: int = Field(
        ..., 
        ge=0, 
        le=1000, 
        description="2-Hour serum insulin in mu U/ml",
        example=0
    )
    bmi: float = Field(
        ..., 
        ge=0.0, 
        le=100.0, 
        description="Body Mass Index (weight in kg/(height in m)^2)",
        example=26.6
    )
    diabetes_pedigree_function: float = Field(
        ..., 
        ge=0.0, 
        le=3.0, 
        description="Diabetes pedigree function (genetic influence)",
        example=0.351
    )
    age: int = Field(
        ..., 
        ge=0, 
        le=120, 
        description="Age in years",
        example=31
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "pregnancies": 1,
                "glucose": 85,
                "blood_pressure": 66,
                "skin_thickness": 29,
                "insulin": 0,
                "bmi": 26.6,
                "diabetes_pedigree_function": 0.351,
                "age": 31
            }
        }


class PredictionResponse(BaseModel):
    """
    Diabetes prediction response
    
    Contains the prediction result and associated metadata.
    """
    prediction: int = Field(..., description="Prediction result: 0 (no diabetes) or 1 (diabetes)")
    probability: float = Field(..., description="Probability of having diabetes (0.0-1.0)")
    prediction_text: str = Field(..., description="Human-readable prediction message")
    
    class Config:
        json_schema_extra = {
            "example": {
                "prediction": 0,
                "probability": 0.1234,
                "prediction_text": "Person does not have diabetes"
            }
        }


class BatchDiabetesInput(BaseModel):
    """
    Batch input for multiple patients
    
    Contains a list of patient data for batch prediction.
    """
    patients: List[DiabetesInput] = Field(..., description="List of patient data objects")
    
    class Config:
        json_schema_extra = {
            "example": {
                "patients": [
                    {
                        "pregnancies": 1,
                        "glucose": 85,
                        "blood_pressure": 66,
                        "skin_thickness": 29,
                        "insulin": 0,
                        "bmi": 26.6,
                        "diabetes_pedigree_function": 0.351,
                        "age": 31
                    },
                    {
                        "pregnancies": 8,
                        "glucose": 183,
                        "blood_pressure": 64,
                        "skin_thickness": 0,
                        "insulin": 0,
                        "bmi": 23.3,
                        "diabetes_pedigree_function": 0.672,
                        "age": 32
                    }
                ]
            }
        }

class BatchPredictionResponse(BaseModel):
    """
    Batch prediction response
    
    Contains predictions for multiple patients.
    """
    predictions: List[PredictionResponse] = Field(..., description="List of prediction results")
    
    class Config:
        json_schema_extra = {
            "example": {
                "predictions": [
                    {
                        "prediction": 0,
                        "probability": 0.1234,
                        "prediction_text": "Person does not have diabetes"
                    },
                    {
                        "prediction": 1,
                        "probability": 0.8765,
                        "prediction_text": "Person has diabetes"
                    }
                ]
            }
        }

@app.get("/", tags=["health"])
async def root():
    """
    Root endpoint with API information
    
    Returns basic information about the API including available endpoints and version.
    """
    return {
        "message": "Diabetes Prediction API",
        "version": "1.0.0",
        "endpoints": {
            "single_prediction": "/predict",
            "batch_prediction": "/predict-batch",
            "health_check": "/health",
            "model_info": "/model-info"
        },
        "documentation": {
            "swagger_ui": "/docs",
            "redoc": "/redoc",
            "openapi_json": "/openapi.json"
        }
    }

@app.get("/health", tags=["health"])
async def health_check():
    """
    Health check endpoint
    
    Check if the API and trained model are working properly.
    
    Returns:
    - **status**: "healthy" if everything is working
    - **model_loaded**: True if the model was loaded successfully
    """
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    return {"status": "healthy", "model_loaded": True}

@app.post("/predict", response_model=PredictionResponse, tags=["predictions"])
async def predict_diabetes(patient_data: DiabetesInput):
    """
    Predict diabetes for a single patient
    
    This endpoint takes patient health parameters and returns a diabetes prediction.
    
    **Input Parameters:**
    - **pregnancies**: Number of pregnancies (0-20)
    - **glucose**: Glucose level in mg/dL (0-300)
    - **blood_pressure**: Blood pressure in mm Hg (0-200)
    - **skin_thickness**: Skin thickness in mm (0-100)
    - **insulin**: Insulin level in mu U/ml (0-1000)
    - **bmi**: Body Mass Index (0.0-100.0)
    - **diabetes_pedigree_function**: Diabetes pedigree function (0.0-3.0)
    - **age**: Age in years (0-120)
    
    **Returns:**
    - **prediction**: 0 (no diabetes) or 1 (diabetes)
    - **probability**: Probability of having diabetes (0.0-1.0)
    - **prediction_text**: Human-readable prediction message
    
    **Example:**
    ```json
    {
      "pregnancies": 1,
      "glucose": 85,
      "blood_pressure": 66,
      "skin_thickness": 29,
      "insulin": 0,
      "bmi": 26.6,
      "diabetes_pedigree_function": 0.351,
      "age": 31
    }
    ```
    """
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:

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
        probability = model.predict_proba(input_data)[0][1]  # Probability of diabetes (class 1)
        
        
        prediction_text = "Person has diabetes" if prediction == 1 else "Person does not have diabetes"
        
        return PredictionResponse(
            prediction=int(prediction),
            probability=float(probability),
            prediction_text=prediction_text
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/predict-batch", response_model=BatchPredictionResponse, tags=["predictions"])
async def predict_diabetes_batch(batch_data: BatchDiabetesInput):
    """
    Predict diabetes for multiple patients
    
    This endpoint processes multiple patients at once and returns predictions for all.
    
    **Input:**
    - **patients**: List of patient data objects, each containing the same parameters as single prediction
    
    **Returns:**
    - **predictions**: List of prediction results for each patient
    
    **Example:**
    ```json
    {
      "patients": [
        {
          "pregnancies": 1,
          "glucose": 85,
          "blood_pressure": 66,
          "skin_thickness": 29,
          "insulin": 0,
          "bmi": 26.6,
          "diabetes_pedigree_function": 0.351,
          "age": 31
        },
        {
          "pregnancies": 8,
          "glucose": 183,
          "blood_pressure": 64,
          "skin_thickness": 0,
          "insulin": 0,
          "bmi": 23.3,
          "diabetes_pedigree_function": 0.672,
          "age": 32
        }
      ]
    }
    ```
    """
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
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
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch prediction error: {str(e)}")

@app.get("/model-info", tags=["model"])
async def get_model_info():
    """
    Get information about the trained model
    
    Returns detailed information about the machine learning model including:
    - Model type and algorithm
    - Feature names and descriptions
    - Target variable information
    - Model parameters and configuration
    
    **Returns:**
    - **model_type**: Type of machine learning model
    - **features**: List of input feature names
    - **target**: Description of the target variable
    - **model_parameters**: Model configuration parameters
    """
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    return {
        "model_type": "Logistic Regression",
        "features": [
            "Pregnancies",
            "Glucose", 
            "BloodPressure",
            "SkinThickness",
            "Insulin",
            "BMI",
            "DiabetesPedigreeFunction",
            "Age"
        ],
        "target": "Outcome (0: No Diabetes, 1: Diabetes)",
        "model_parameters": str(model.get_params())
    }

# Custom OpenAPI configuration
def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    
    # Add custom tags
    openapi_schema["tags"] = [
        {
            "name": "predictions",
            "description": "Operations for diabetes prediction. These endpoints take patient health data and return diabetes risk predictions.",
        },
        {
            "name": "health",
            "description": "Health check and monitoring endpoints. Use these to verify API status and model availability.",
        },
        {
            "name": "model",
            "description": "Model information and metadata endpoints. Get details about the trained machine learning model.",
        },
    ]
    
    # Add security schemes (if needed)
    openapi_schema["components"]["securitySchemes"] = {
        "ApiKeyAuth": {
            "type": "apiKey",
            "in": "header",
            "name": "X-API-Key",
        }
    }
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) 