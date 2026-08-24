# Diabetes Prediction API

A FastAPI backend for diabetes prediction using a trained logistic regression model. This API provides endpoints to predict diabetes risk based on patient health parameters.

## Features

- **Single Prediction**: Predict diabetes for individual patients
- **Batch Prediction**: Predict diabetes for multiple patients at once
- **Health Check**: Monitor API and model status
- **Model Information**: Get details about the trained model
- **Input Validation**: Automatic validation of input parameters
- **Interactive Documentation**: Auto-generated API documentation

## Setup

### Prerequisites

- Python 3.8 or higher
- The trained model file: `diabetes_logistic_regression_model.pkl`
- The dataset file: `diabetes.csv`

### Installation

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Verify files are present**:
   - `diabetes_logistic_regression_model.pkl` (trained model)
   - `diabetes.csv` (dataset)
   - `main.py` (FastAPI application)

### Running the API

1. **Start the server**:
   ```bash
   python main.py
   ```
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

2. **Access the API**:
   - API will be available at: `http://localhost:8000`
   - Interactive documentation: `http://localhost:8000/docs`
   - Alternative documentation: `http://localhost:8000/redoc`

## API Endpoints

### 1. Root Endpoint
- **URL**: `GET /`
- **Description**: Get API information and available endpoints
- **Response**: API metadata

### 2. Health Check
- **URL**: `GET /health`
- **Description**: Check if the API and model are working
- **Response**: Health status

### 3. Single Prediction
- **URL**: `POST /predict`
- **Description**: Predict diabetes for a single patient
- **Input**: Patient health parameters
- **Response**: Prediction result with probability

### 4. Batch Prediction
- **URL**: `POST /predict-batch`
- **Description**: Predict diabetes for multiple patients
- **Input**: List of patient health parameters
- **Response**: List of prediction results

### 5. Model Information
- **URL**: `GET /model-info`
- **Description**: Get information about the trained model
- **Response**: Model details and features

## Input Parameters

The API expects the following patient parameters:

| Parameter | Type | Range | Description |
|-----------|------|-------|-------------|
| `pregnancies` | int | 0-20 | Number of pregnancies |
| `glucose` | int | 0-300 | Glucose level (mg/dL) |
| `blood_pressure` | int | 0-200 | Blood pressure (mm Hg) |
| `skin_thickness` | int | 0-100 | Skin thickness (mm) |
| `insulin` | int | 0-1000 | Insulin level (mu U/ml) |
| `bmi` | float | 0.0-100.0 | Body Mass Index |
| `diabetes_pedigree_function` | float | 0.0-3.0 | Diabetes pedigree function |
| `age` | int | 0-120 | Age in years |

## Usage Examples

### Single Prediction

```python
import requests

# Patient data
patient_data = {
    "pregnancies": 1,
    "glucose": 85,
    "blood_pressure": 66,
    "skin_thickness": 29,
    "insulin": 0,
    "bmi": 26.6,
    "diabetes_pedigree_function": 0.351,
    "age": 31
}

# Make prediction
response = requests.post("http://localhost:8000/predict", json=patient_data)
result = response.json()

print(f"Prediction: {result['prediction']}")
print(f"Probability: {result['probability']:.4f}")
print(f"Text: {result['prediction_text']}")
```

### Batch Prediction

```python
import requests

# Multiple patients data
batch_data = {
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

# Make batch prediction
response = requests.post("http://localhost:8000/predict-batch", json=batch_data)
results = response.json()

for i, prediction in enumerate(results['predictions'], 1):
    print(f"Patient {i}: {prediction['prediction_text']}")
```

### Using cURL

```bash
# Single prediction
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{
       "pregnancies": 1,
       "glucose": 85,
       "blood_pressure": 66,
       "skin_thickness": 29,
       "insulin": 0,
       "bmi": 26.6,
       "diabetes_pedigree_function": 0.351,
       "age": 31
     }'

# Health check
curl -X GET "http://localhost:8000/health"
```

## Testing

Run the test script to verify the API functionality:

```bash
python test_api.py
```

This will test all endpoints with sample data from the original notebook.

## Response Format

### Single Prediction Response
```json
{
  "prediction": 0,
  "probability": 0.1234,
  "prediction_text": "Person does not have diabetes"
}
```

### Batch Prediction Response
```json
{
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
```

## Model Information

The API uses a logistic regression model trained on the Pima Indians Diabetes Database with the following characteristics:

- **Model Type**: Logistic Regression
- **Features**: 8 health parameters
- **Target**: Binary classification (0: No Diabetes, 1: Diabetes)
- **Accuracy**: ~79.7% (based on test set)

## Error Handling

The API includes comprehensive error handling:

- **400 Bad Request**: Invalid input parameters
- **500 Internal Server Error**: Model loading or prediction errors
- **Validation Errors**: Automatic input validation with detailed error messages

## Development

### Project Structure
```
project-backend/
├── main.py                          # FastAPI application
├── test_api.py                      # Test script
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── diabetes_logistic_regression_model.pkl  # Trained model
├── diabetes.csv                     # Dataset
└── logistic_regression.ipynb        # Original notebook
```

### Adding New Features

1. **New Endpoints**: Add new route functions in `main.py`
2. **Input Validation**: Modify Pydantic models for new parameters
3. **Error Handling**: Add appropriate exception handling
4. **Testing**: Update `test_api.py` with new test cases

## License

This project is for educational and research purposes. The diabetes prediction model should not be used for actual medical diagnosis without proper validation and clinical approval. 
