# 🔧 Troubleshooting Guide

This guide helps you resolve common issues with the Diabetes Prediction API.

## 🚨 Common Issues & Solutions

### 1. Port Already in Use Error

**Error:**
```
ERROR: [Errno 10048] error while attempting to bind on address ('0.0.0.0', 8000): only one usage of each socket address (protocol/network address/port) is normally permitted
```

**Solutions:**

#### Option A: Use the Fixed Server Script (Recommended)
```bash
python start_server_fixed.py
```
This script automatically handles port conflicts.

#### Option B: Manual Port Management
```bash
# Check what's using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F

# Or use a different port
python main.py --port 8001
```

#### Option C: Use Different Port
```bash
# Start on port 8001
python -m uvicorn main:app --host 0.0.0.0 --port 8001
```

### 2. Pydantic Warning

**Warning:**
```
UserWarning: Valid config keys have changed in V2:
* 'schema_extra' has been renamed to 'json_schema_extra'
```

**Solution:** ✅ **FIXED**
- Updated all `schema_extra` to `json_schema_extra` in `main.py`
- This warning should no longer appear

### 3. Model Not Found Error

**Error:**
```
Error loading model: [Errno 2] No such file or directory: 'diabetes_logistic_regression_model.pkl'
```

**Solution:**
1. Ensure `diabetes_logistic_regression_model.pkl` exists in the project directory
2. Run the notebook to generate the model if missing:
   ```bash
   jupyter notebook logistic_regression.ipynb
   ```

### 4. Missing Dependencies

**Error:**
```
ModuleNotFoundError: No module named 'fastapi'
```

**Solution:**
```bash
pip install -r requirements.txt
```

### 5. Permission Errors

**Error:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
- Run as administrator (Windows)
- Check file permissions
- Ensure you have write access to the directory

## 🛠️ Quick Fixes

### Reset Everything
```bash
# 1. Stop all Python processes
taskkill /F /IM python.exe

# 2. Clear port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# 3. Start fresh
python start_server_fixed.py
```

### Alternative Startup Methods

#### Method 1: Direct Uvicorn
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### Method 2: Fixed Script
```bash
python start_server_fixed.py
```

#### Method 3: Different Port
```bash
python start_server_fixed.py 8001
```

## 🔍 Diagnostic Commands

### Check System Status
```bash
# Check Python processes
tasklist | findstr python

# Check port usage
netstat -ano | findstr :8000

# Check file existence
dir *.pkl
dir *.py
```

### Test API Health
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test with Python
python test_api.py
```

## 📋 Pre-Startup Checklist

Before starting the server, ensure:

- ✅ `main.py` exists
- ✅ `requirements.txt` exists
- ✅ `diabetes_logistic_regression_model.pkl` exists
- ✅ All dependencies installed: `pip install -r requirements.txt`
- ✅ Port 8000 is free (or use different port)
- ✅ Python 3.7+ is installed

## 🚀 Deployment Issues

### Local Testing Issues
1. **Port conflicts**: Use `start_server_fixed.py`
2. **Model loading**: Ensure `.pkl` file exists
3. **Dependencies**: Run `pip install -r requirements.txt`

### Online Deployment Issues
1. **Build failures**: Check `requirements.txt` versions
2. **Model not found**: Ensure model file is in repository
3. **Cold starts**: Normal for free tiers

## 📞 Getting Help

If you're still having issues:

1. **Check logs**: Look at terminal output for error messages
2. **Verify files**: Ensure all required files exist
3. **Test step by step**: Use `test_api.py` to verify functionality
4. **Try different port**: Use port 8001 or 8002

## 🎯 Success Indicators

Your API is working correctly when:

- ✅ Server starts without errors
- ✅ Health check returns: `{"status": "healthy", "model_loaded": true}`
- ✅ Swagger UI accessible at: `http://localhost:8000/docs`
- ✅ Predictions work: `python test_api.py` passes all tests
- ✅ No Pydantic warnings in console

## 🔄 Recovery Steps

If something breaks:

1. **Stop all processes**: `taskkill /F /IM python.exe`
2. **Clear ports**: Kill processes using port 8000
3. **Restart fresh**: `python start_server_fixed.py`
4. **Test**: `python test_api.py`

Your API should be working perfectly now! 🎉 