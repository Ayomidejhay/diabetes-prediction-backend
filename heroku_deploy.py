#!/usr/bin/env python3
"""
Heroku Deployment Configuration for Diabetes Prediction API
"""

import os
import json

def create_procfile():
    """Create Procfile for Heroku"""
    procfile_content = "web: uvicorn main:app --host 0.0.0.0 --port $PORT"
    
    with open("Procfile", "w") as f:
        f.write(procfile_content)
    
    print("✅ Created Procfile")
    return "Procfile"

def create_runtime_txt():
    """Create runtime.txt for Python version"""
    runtime_content = "python-3.9.18"
    
    with open("runtime.txt", "w") as f:
        f.write(runtime_content)
    
    print("✅ Created runtime.txt")
    return "runtime.txt"

def create_app_json():
    """Create app.json for Heroku app configuration"""
    app_config = {
        "name": "diabetes-prediction-api",
        "description": "FastAPI backend for diabetes prediction using machine learning",
        "repository": "https://github.com/yourusername/your-repo-name",
        "logo": "https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png",
        "keywords": ["python", "fastapi", "machine-learning", "diabetes", "healthcare"],
        "env": {
            "PYTHON_VERSION": {
                "description": "Python version to use",
                "value": "3.9.18"
            }
        },
        "formation": {
            "web": {
                "quantity": 1,
                "size": "basic"
            }
        },
        "buildpacks": [
            {
                "url": "heroku/python"
            }
        ]
    }
    
    with open("app.json", "w") as f:
        json.dump(app_config, f, indent=2)
    
    print("✅ Created app.json")
    return "app.json"

def main():
    """Create Heroku deployment files"""
    print("🦸 Creating Heroku Deployment Files")
    print("=" * 50)
    
    try:
        # Create deployment files
        procfile = create_procfile()
        runtime_txt = create_runtime_txt()
        app_json = create_app_json()
        
        print(f"\n📁 Created Files:")
        print(f"   - {procfile}")
        print(f"   - {runtime_txt}")
        print(f"   - {app_json}")
        
        print(f"\n🌐 Deployment Steps:")
        print(f"   1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli")
        print(f"   2. Login to Heroku: heroku login")
        print(f"   3. Create app: heroku create your-app-name")
        print(f"   4. Add files to git: git add .")
        print(f"   5. Commit: git commit -m 'Deploy to Heroku'")
        print(f"   6. Deploy: git push heroku main")
        print(f"   7. Open app: heroku open")
        
        print(f"\n⚙️  Configuration:")
        print(f"   - Buildpack: heroku/python")
        print(f"   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT")
        print(f"   - Environment: Python 3.9.18")
        
        print(f"\n🔗 After Deployment:")
        print(f"   - Your API will be available at: https://your-app-name.herokuapp.com")
        print(f"   - Swagger UI: https://your-app-name.herokuapp.com/docs")
        print(f"   - Health Check: https://your-app-name.herokuapp.com/health")
        
        print(f"\n💡 Heroku Benefits:")
        print(f"   - Free tier available (with limitations)")
        print(f"   - Automatic HTTPS")
        print(f"   - Custom domains")
        print(f"   - Add-ons ecosystem")
        print(f"   - CLI tools")
        
        print(f"\n⚠️  Important Notes:")
        print(f"   - Heroku free tier was discontinued in 2022")
        print(f"   - Consider Render or Railway for free hosting")
        print(f"   - Paid plans start at $7/month")
        
    except Exception as e:
        print(f"❌ Error creating Heroku files: {e}")

if __name__ == "__main__":
    main() 