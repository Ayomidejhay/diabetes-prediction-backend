#!/usr/bin/env python3
"""
Railway Deployment Configuration for Diabetes Prediction API
"""

import os
import json

def create_railway_config():
    """Create Railway configuration files"""
    
    # Create railway.json for Railway deployment
    railway_config = {
        "$schema": "https://railway.app/railway.schema.json",
        "build": {
            "builder": "NIXPACKS"
        },
        "deploy": {
            "startCommand": "uvicorn main:app --host 0.0.0.0 --port $PORT",
            "healthcheckPath": "/health",
            "healthcheckTimeout": 300,
            "restartPolicyType": "ON_FAILURE",
            "restartPolicyMaxRetries": 10
        }
    }
    
    with open("railway.json", "w") as f:
        json.dump(railway_config, f, indent=2)
    
    print("✅ Created railway.json")
    return "railway.json"

def create_nixpacks_toml():
    """Create nixpacks.toml for Railway build configuration"""
    nixpacks_content = """[phases.setup]
nixPkgs = ["python39", "python39Packages.pip"]

[phases.install]
cmds = ["pip install -r requirements.txt"]

[phases.build]
cmds = ["echo 'Build completed'"]

[start]
cmd = "uvicorn main:app --host 0.0.0.0 --port $PORT"
"""
    
    with open("nixpacks.toml", "w") as f:
        f.write(nixpacks_content)
    
    print("✅ Created nixpacks.toml")
    return "nixpacks.toml"

def main():
    """Create Railway deployment files"""
    print("🚂 Creating Railway Deployment Files")
    print("=" * 50)
    
    try:
        # Create deployment files
        railway_json = create_railway_config()
        nixpacks_toml = create_nixpacks_toml()
        
        print(f"\n📁 Created Files:")
        print(f"   - {railway_json}")
        print(f"   - {nixpacks_toml}")
        
        print(f"\n🌐 Deployment Steps:")
        print(f"   1. Go to https://railway.app")
        print(f"   2. Sign up/Login with GitHub")
        print(f"   3. Click 'New Project'")
        print(f"   4. Select 'Deploy from GitHub repo'")
        print(f"   5. Choose this repository")
        print(f"   6. Railway will auto-detect Python")
        print(f"   7. Click 'Deploy Now'")
        
        print(f"\n⚙️  Configuration:")
        print(f"   - Build: Automatic with Nixpacks")
        print(f"   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT")
        print(f"   - Health Check: /health endpoint")
        print(f"   - Environment: Python 3.9")
        
        print(f"\n🔗 After Deployment:")
        print(f"   - Your API will be available at: https://your-app-name.railway.app")
        print(f"   - Swagger UI: https://your-app-name.railway.app/docs")
        print(f"   - Health Check: https://your-app-name.railway.app/health")
        
        print(f"\n💡 Railway Benefits:")
        print(f"   - Free tier with generous limits")
        print(f"   - Automatic HTTPS")
        print(f"   - Custom domains")
        print(f"   - Environment variables")
        print(f"   - Database integration")
        
    except Exception as e:
        print(f"❌ Error creating Railway files: {e}")

if __name__ == "__main__":
    main() 