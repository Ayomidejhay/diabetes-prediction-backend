# Swagger/OpenAPI Guide for Diabetes Prediction API

This guide explains how to use and customize the Swagger/OpenAPI documentation for your Diabetes Prediction API.

## 🚀 Quick Start

### 1. Start the API Server
```bash
python main.py
```

### 2. Access Swagger Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 📚 Available Documentation Interfaces

### Swagger UI (`/docs`)
- **Interactive**: Test endpoints directly from the browser
- **Try it out**: Execute API calls with real data
- **Schema validation**: Automatic input validation
- **Response examples**: See actual API responses

### ReDoc (`/redoc`)
- **Clean design**: Modern, responsive documentation
- **Better readability**: Optimized for reading
- **Search functionality**: Quick endpoint discovery
- **Mobile friendly**: Works well on all devices

### OpenAPI JSON (`/openapi.json`)
- **Machine readable**: For integration with other tools
- **API clients**: Generate client code automatically
- **External tools**: Import into Postman, Insomnia, etc.

## 🔧 Generating OpenAPI Specifications

### Generate JSON and YAML Files
```bash
python generate_openapi.py
```

This creates:
- `openapi.json` - JSON format specification
- `openapi.yaml` - YAML format specification

### Use with External Tools

#### Postman
1. Import the `openapi.json` file
2. Postman will automatically create a collection
3. All endpoints will be available with example data

#### Insomnia
1. Create a new API specification
2. Import the `openapi.json` file
3. All endpoints and schemas will be available

#### Swagger Editor
1. Go to https://editor.swagger.io/
2. Paste the contents of `openapi.json`
3. View and edit the specification

## 🏷️ API Organization

The API is organized into three main categories:

### 1. Predictions (`/predict`, `/predict-batch`)
- **Single prediction**: Process one patient at a time
- **Batch prediction**: Process multiple patients
- **Input validation**: Automatic range checking
- **Example data**: Pre-filled with realistic values

### 2. Health (`/`, `/health`)
- **API status**: Check if the service is running
- **Model status**: Verify model is loaded
- **Endpoint information**: List all available endpoints

### 3. Model (`/model-info`)
- **Model details**: Algorithm and configuration
- **Feature information**: Input parameter descriptions
- **Performance metrics**: Model accuracy and parameters

## 📝 Enhanced Documentation Features

### Input Validation
All endpoints include automatic validation:
- **Range checking**: Medical value ranges enforced
- **Type validation**: Proper data types required
- **Required fields**: All fields are mandatory
- **Error messages**: Clear validation feedback

### Example Data
Each endpoint includes realistic example data:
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

### Response Schemas
Detailed response documentation:
- **Prediction result**: Binary classification (0/1)
- **Probability score**: Confidence level (0.0-1.0)
- **Human-readable text**: Clear interpretation

## 🛠️ Customization Options

### Modify API Information
Edit the FastAPI app configuration in `main.py`:

```python
app = FastAPI(
    title="Your Custom Title",
    description="Your custom description",
    version="2.0.0",
    contact={
        "name": "Your Name",
        "email": "your.email@example.com",
    },
    license_info={
        "name": "Your License",
        "url": "https://your-license-url.com",
    },
)
```

### Add Custom Tags
```python
tags=[
    {
        "name": "custom-tag",
        "description": "Custom tag description",
    },
]
```

### Customize Endpoint Documentation
```python
@app.post("/custom-endpoint", tags=["custom-tag"])
async def custom_endpoint():
    """
    Custom endpoint with detailed documentation.
    
    **Features:**
    - Feature 1
    - Feature 2
    
    **Returns:**
    - Custom response format
    """
    pass
```

## 🔒 Security (Optional)

The API includes a basic security scheme that you can enable:

### API Key Authentication
```python
# In the custom_openapi() function
openapi_schema["components"]["securitySchemes"] = {
    "ApiKeyAuth": {
        "type": "apiKey",
        "in": "header",
        "name": "X-API-Key",
    }
}
```

### Apply Security to Endpoints
```python
@app.post("/secure-endpoint", dependencies=[Depends(verify_api_key)])
async def secure_endpoint():
    pass
```

## 📊 Testing with Swagger UI

### 1. Single Prediction Test
1. Go to http://localhost:8000/docs
2. Click on `POST /predict`
3. Click "Try it out"
4. Use the example data or modify it
5. Click "Execute"
6. View the response

### 2. Batch Prediction Test
1. Click on `POST /predict-batch`
2. Click "Try it out"
3. Use the provided example with multiple patients
4. Click "Execute"
5. View predictions for all patients

### 3. Health Check Test
1. Click on `GET /health`
2. Click "Try it out"
3. Click "Execute"
4. Verify API and model status

## 🌐 Integration Examples

### Python Client Generation
```bash
# Install openapi-generator-cli
npm install @openapitools/openapi-generator-cli

# Generate Python client
openapi-generator-cli generate -i openapi.json -g python -o python-client
```

### JavaScript Client Generation
```bash
# Generate JavaScript client
openapi-generator-cli generate -i openapi.json -g javascript -o js-client
```

### cURL Examples
```bash
# Health check
curl -X GET "http://localhost:8000/health"

# Single prediction
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d @example_patient.json

# Batch prediction
curl -X POST "http://localhost:8000/predict-batch" \
     -H "Content-Type: application/json" \
     -d @batch_patients.json
```

## 🎯 Best Practices

### 1. Documentation
- Keep descriptions clear and concise
- Include realistic examples
- Document all possible responses
- Add medical disclaimers where appropriate

### 2. Validation
- Use appropriate field constraints
- Provide meaningful error messages
- Include example values for all fields
- Validate medical value ranges

### 3. Organization
- Group related endpoints with tags
- Use consistent naming conventions
- Provide clear endpoint descriptions
- Include usage examples

### 4. Testing
- Test all endpoints through Swagger UI
- Verify input validation works correctly
- Check response formats
- Test error scenarios

## 🚨 Troubleshooting

### Common Issues

#### 1. Model Not Loading
```
Error: Model not loaded
```
**Solution**: Ensure `diabetes_logistic_regression_model.pkl` exists in the project directory.

#### 2. Validation Errors
```
ValidationError: 1 validation error for DiabetesInput
```
**Solution**: Check that input values are within the specified ranges.

#### 3. Port Already in Use
```
Error: [Errno 98] Address already in use
```
**Solution**: Change the port in `main.py` or kill the existing process.

### Getting Help
- Check the API logs for detailed error messages
- Use the `/health` endpoint to verify system status
- Review the OpenAPI specification for endpoint details
- Test with the provided example data

## 📈 Next Steps

1. **Deploy to Production**: Set up proper hosting and domain
2. **Add Authentication**: Implement API key or OAuth2
3. **Rate Limiting**: Add request throttling
4. **Monitoring**: Add logging and metrics
5. **Caching**: Implement response caching
6. **Load Balancing**: Scale for high traffic

Your Diabetes Prediction API is now fully documented and ready for use with Swagger/OpenAPI! 🎉 