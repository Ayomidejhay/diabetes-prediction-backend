import requests
import json

# API base URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test the health check endpoint"""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 50)

def test_single_prediction():
    """Test single prediction endpoint"""
    print("Testing single prediction...")
    
    # Test data from the notebook examples
    test_cases = [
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
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}:")
        print(f"Input: {test_case}")
        
        response = requests.post(f"{BASE_URL}/predict", json=test_case)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Prediction: {result['prediction']}")
            print(f"Probability: {result['probability']:.4f}")
            print(f"Text: {result['prediction_text']}")
        else:
            print(f"Error: {response.text}")
        
        print("-" * 50)

def test_batch_prediction():
    """Test batch prediction endpoint"""
    print("Testing batch prediction...")
    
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
            },
            {
                "pregnancies": 3,
                "glucose": 120,
                "blood_pressure": 80,
                "skin_thickness": 35,
                "insulin": 150,
                "bmi": 28.5,
                "diabetes_pedigree_function": 0.456,
                "age": 45
            }
        ]
    }
    
    response = requests.post(f"{BASE_URL}/predict-batch", json=batch_data)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        results = response.json()
        for i, prediction in enumerate(results['predictions'], 1):
            print(f"Patient {i}:")
            print(f"  Prediction: {prediction['prediction']}")
            print(f"  Probability: {prediction['probability']:.4f}")
            print(f"  Text: {prediction['prediction_text']}")
    else:
        print(f"Error: {response.text}")
    
    print("-" * 50)

def test_model_info():
    """Test model info endpoint"""
    print("Testing model info...")
    response = requests.get(f"{BASE_URL}/model-info")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        info = response.json()
        print(f"Model Type: {info['model_type']}")
        print(f"Features: {info['features']}")
        print(f"Target: {info['target']}")
    else:
        print(f"Error: {response.text}")
    
    print("-" * 50)

def main():
    """Run all tests"""
    print("Diabetes Prediction API Test Suite")
    print("=" * 50)
    
    try:
        # Test all endpoints
        test_health_check()
        test_single_prediction()
        test_batch_prediction()
        test_model_info()
        
        print("All tests completed!")
        
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API. Make sure the server is running on http://localhost:8000")
        print("To start the server, run: python main.py")
    except Exception as e:
        print(f"Error during testing: {e}")

if __name__ == "__main__":
    main() 