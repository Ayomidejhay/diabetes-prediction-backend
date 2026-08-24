#!/usr/bin/env python3
"""
Test script for deployed Diabetes Prediction API
"""

import requests
import json
import sys

def test_deployed_api(base_url):
    """Test the deployed API endpoints"""
    
    print(f"🧪 Testing Deployed API: {base_url}")
    print("=" * 60)
    
    # Test health check
    print("1. Testing Health Check...")
    try:
        response = requests.get(f"{base_url}/health", timeout=10)
        if response.status_code == 200:
            print(f"   ✅ Health Check: {response.json()}")
        else:
            print(f"   ❌ Health Check Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Health Check Error: {e}")
        return False
    
    # Test single prediction
    print("\n2. Testing Single Prediction...")
    test_data = {
        "pregnancies": 1,
        "glucose": 85,
        "blood_pressure": 66,
        "skin_thickness": 29,
        "insulin": 0,
        "bmi": 26.6,
        "diabetes_pedigree_function": 0.351,
        "age": 31
    }
    
    try:
        response = requests.post(
            f"{base_url}/predict", 
            json=test_data, 
            timeout=10
        )
        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Prediction: {result['prediction_text']}")
            print(f"   📊 Probability: {result['probability']:.4f}")
        else:
            print(f"   ❌ Prediction Failed: {response.status_code}")
            print(f"   📄 Response: {response.text}")
            return False
    except Exception as e:
        print(f"   ❌ Prediction Error: {e}")
        return False
    
    # Test batch prediction
    print("\n3. Testing Batch Prediction...")
    batch_data = {
        "patients": [
            test_data,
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
    
    try:
        response = requests.post(
            f"{base_url}/predict-batch", 
            json=batch_data, 
            timeout=10
        )
        if response.status_code == 200:
            results = response.json()
            print(f"   ✅ Batch Prediction: {len(results['predictions'])} patients processed")
            for i, pred in enumerate(results['predictions'], 1):
                print(f"      Patient {i}: {pred['prediction_text']}")
        else:
            print(f"   ❌ Batch Prediction Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Batch Prediction Error: {e}")
        return False
    
    # Test model info
    print("\n4. Testing Model Info...")
    try:
        response = requests.get(f"{base_url}/model-info", timeout=10)
        if response.status_code == 200:
            info = response.json()
            print(f"   ✅ Model Type: {info['model_type']}")
            print(f"   📋 Features: {len(info['features'])} parameters")
        else:
            print(f"   ❌ Model Info Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ Model Info Error: {e}")
        return False
    
    # Test Swagger UI
    print("\n5. Testing Swagger UI...")
    try:
        response = requests.get(f"{base_url}/docs", timeout=10)
        if response.status_code == 200:
            print(f"   ✅ Swagger UI: Accessible")
        else:
            print(f"   ⚠️  Swagger UI: {response.status_code}")
    except Exception as e:
        print(f"   ⚠️  Swagger UI Error: {e}")
    
    print("\n🎉 All Tests Completed Successfully!")
    print(f"📚 API Documentation: {base_url}/docs")
    print(f"📖 Alternative Docs: {base_url}/redoc")
    print(f"🔗 OpenAPI Spec: {base_url}/openapi.json")
    
    return True

def main():
    """Main function"""
    print("🚀 Deployed API Test Suite")
    print("=" * 60)
    
    # Get the base URL from command line or use default
    if len(sys.argv) > 1:
        base_url = sys.argv[1].rstrip('/')
    else:
        print("Usage: python test_deployed_api.py <your-api-url>")
        print("Example: python test_deployed_api.py https://your-app-name.onrender.com")
        print("\nOr enter your API URL:")
        base_url = input("API URL: ").strip().rstrip('/')
    
    if not base_url:
        print("❌ No API URL provided")
        sys.exit(1)
    
    # Test the deployed API
    success = test_deployed_api(base_url)
    
    if success:
        print("\n✅ Deployment Test: PASSED")
        print("🎯 Your API is working correctly!")
    else:
        print("\n❌ Deployment Test: FAILED")
        print("🔧 Check your deployment and try again")
        sys.exit(1)

if __name__ == "__main__":
    main() 