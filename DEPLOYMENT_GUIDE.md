# 🚀 Deployment Guide - Host Your Diabetes Prediction API Online

This guide will help you deploy your FastAPI diabetes prediction application to various cloud platforms.

## 🎯 Quick Start - Choose Your Platform

### Option 1: **Render** (Recommended - Free & Easy) ⭐
```bash
python render_deploy.py
```

### Option 2: **Railway** (Great Free Alternative)
```bash
python railway_deploy.py
```

### Option 3: **Heroku** (Classic Choice - Paid)
```bash
python heroku_deploy.py
```

## 📋 Prerequisites

Before deploying, make sure you have:

1. **GitHub Repository**: Your code should be in a GitHub repository
2. **All Required Files**: 
   - `main.py` (FastAPI application)
   - `requirements.txt` (dependencies)
   - `diabetes_logistic_regression_model.pkl` (trained model)
   - `diabetes.csv` (dataset)

## 🌐 Platform Comparison

| Platform | Free Tier | Ease of Use | Performance | Custom Domain |
|----------|-----------|-------------|-------------|---------------|
| **Render** | ✅ Yes | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ✅ Yes |
| **Railway** | ✅ Yes | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ✅ Yes |
| **Heroku** | ❌ No | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ✅ Yes |

## 🎨 Render Deployment (Recommended)

### Step 1: Generate Deployment Files
```bash
python render_deploy.py
```

### Step 2: Deploy to Render
1. Go to [render.com](https://render.com)
2. Sign up/Login with GitHub
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Select this repository
6. Render will auto-detect Python
7. Click "Create Web Service"

### Step 3: Configuration
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- **Environment**: Python 3.9

### Step 4: Access Your API
- **API URL**: `https://your-app-name.onrender.com`
- **Swagger UI**: `https://your-app-name.onrender.com/docs`
- **Health Check**: `https://your-app-name.onrender.com/health`

## 🚂 Railway Deployment

### Step 1: Generate Deployment Files
```bash
python railway_deploy.py
```

### Step 2: Deploy to Railway
1. Go to [railway.app](https://railway.app)
2. Sign up/Login with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose this repository
6. Click "Deploy Now"

### Step 3: Access Your API
- **API URL**: `https://your-app-name.railway.app`
- **Swagger UI**: `https://your-app-name.railway.app/docs`
- **Health Check**: `https://your-app-name.railway.app/health`

## 🦸 Heroku Deployment

### Step 1: Generate Deployment Files
```bash
python heroku_deploy.py
```

### Step 2: Install Heroku CLI
```bash
# Windows
# Download from: https://devcenter.heroku.com/articles/heroku-cli

# macOS
brew tap heroku/brew && brew install heroku

# Linux
curl https://cli-assets.heroku.com/install.sh | sh
```

### Step 3: Deploy to Heroku
```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Add files to git
git add .
git commit -m "Deploy to Heroku"

# Deploy
git push heroku main

# Open app
heroku open
```

### Step 4: Access Your API
- **API URL**: `https://your-app-name.herokuapp.com`
- **Swagger UI**: `https://your-app-name.herokuapp.com/docs`
- **Health Check**: `https://your-app-name.herokuapp.com/health`

## 🔧 Post-Deployment Configuration

### Update Server URLs
After deployment, update the server URLs in `main.py`:

```python
servers=[
    {"url": "http://localhost:8000", "description": "Development server"},
    {"url": "https://your-app-name.onrender.com", "description": "Production server"},
],
```

### Test Your Deployed API
```bash
# Test health check
curl https://your-app-name.onrender.com/health

# Test prediction
curl -X POST "https://your-app-name.onrender.com/predict" \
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
```

## 🎯 Custom Domain Setup

### Render
1. Go to your app dashboard
2. Click "Settings" → "Custom Domains"
3. Add your domain
4. Update DNS records as instructed

### Railway
1. Go to your project dashboard
2. Click "Settings" → "Domains"
3. Add your custom domain
4. Update DNS records

### Heroku
```bash
# Add custom domain
heroku domains:add yourdomain.com

# Update DNS records as shown
```

## 🔒 Environment Variables

### Secure Configuration
For production, consider adding environment variables:

```python
import os

# In main.py
MODEL_PATH = os.getenv("MODEL_PATH", "diabetes_logistic_regression_model.pkl")
API_KEY = os.getenv("API_KEY", None)
```

### Platform-Specific Setup

#### Render
1. Go to app dashboard
2. Click "Environment" → "Environment Variables"
3. Add your variables

#### Railway
1. Go to project dashboard
2. Click "Variables" tab
3. Add your environment variables

#### Heroku
```bash
# Set environment variables
heroku config:set MODEL_PATH=diabetes_logistic_regression_model.pkl
heroku config:set API_KEY=your-secret-key
```

## 📊 Monitoring & Logs

### View Logs

#### Render
- Go to app dashboard → "Logs"

#### Railway
- Go to project dashboard → "Deployments" → "View Logs"

#### Heroku
```bash
# View logs
heroku logs --tail

# View recent logs
heroku logs --num 100
```

### Health Monitoring
Your API includes a health check endpoint:
- **URL**: `/health`
- **Response**: `{"status": "healthy", "model_loaded": true}`

## 🚨 Troubleshooting

### Common Issues

#### 1. Model Not Found
```
Error: Model not loaded
```
**Solution**: Ensure `diabetes_logistic_regression_model.pkl` is in your repository.

#### 2. Build Failures
```
Error: Failed to install dependencies
```
**Solution**: Check `requirements.txt` for correct package versions.

#### 3. Port Issues
```
Error: Port already in use
```
**Solution**: Use `$PORT` environment variable (already configured).

#### 4. Cold Starts
```
Error: First request is slow
```
**Solution**: This is normal for free tiers. Consider upgrading for better performance.

### Performance Optimization

#### 1. Model Loading
```python
# Cache the model in memory
model = None

def load_model():
    global model
    if model is None:
        model = joblib.load('diabetes_logistic_regression_model.pkl')
    return model
```

#### 2. Response Caching
```python
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

# Add caching for predictions
@cache(expire=3600)  # Cache for 1 hour
async def predict_diabetes(patient_data: DiabetesInput):
    # Your prediction logic
    pass
```

## 🎉 Success Checklist

After deployment, verify:

- ✅ [ ] API responds to health check
- ✅ [ ] Swagger UI is accessible
- ✅ [ ] Single prediction endpoint works
- ✅ [ ] Batch prediction endpoint works
- ✅ [ ] Model info endpoint works
- ✅ [ ] HTTPS is enabled
- ✅ [ ] Custom domain works (if configured)
- ✅ [ ] Environment variables are set
- ✅ [ ] Logs are accessible

## 📈 Scaling Considerations

### Free Tier Limitations
- **Render**: 750 hours/month, sleep after 15 minutes
- **Railway**: $5 credit/month, pay-as-you-go
- **Heroku**: No free tier, starts at $7/month

### Upgrade Paths
1. **Render**: $7/month for always-on service
2. **Railway**: Pay for additional usage
3. **Heroku**: Various dyno sizes available

## 🎯 Next Steps

1. **Monitor Performance**: Set up logging and monitoring
2. **Add Authentication**: Implement API key or OAuth2
3. **Rate Limiting**: Add request throttling
4. **Database Integration**: Add persistent storage
5. **CI/CD Pipeline**: Automate deployments
6. **Load Balancing**: Scale for high traffic

Your Diabetes Prediction API is now ready for production! 🚀 