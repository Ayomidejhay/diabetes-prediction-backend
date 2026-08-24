#!/usr/bin/env python3
"""
Render Deployment Configuration for Diabetes Prediction API
"""

import os
import json

def create_render_config():
    """Create Render configuration files"""
    
    # Create render.yaml for Render deployment
    render_config = {
        "services": [
            {
                "type": "web",
                "name": "diabetes-prediction-api",
                "env": "python",
                "plan": "free",
                "buildCommand": "pip install -r requirements.txt",
                "startCommand": "uvicorn main:app --host 0.0.0.0 --port $PORT",
                "envVars": [
                    {
                        "key": "PYTHON_VERSION",
                        "value": "3.9"
                    }
                ]
            }
        ]
    }
    
    with open("render.yaml", "w") as f:
        import yaml
        yaml.dump(render_config, f, default_flow_style=False)
    
    print("✅ Created render.yaml")
    return "render.yaml"

def create_procfile():
    """Create Procfile for web server"""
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

def main():
    """Create all deployment files"""
    print("🚀 Creating Render Deployment Files")
    print("=" * 50)
    
    try:
        # Create deployment files
        render_yaml = create_render_config()
        procfile = create_procfile()
        runtime_txt = create_runtime_txt()
        
        print(f"\n📁 Created Files:")
        print(f"   - {render_yaml}")
        print(f"   - {procfile}")
        print(f"   - {runtime_txt}")
        
        print(f"\n🌐 Deployment Steps:")
        print(f"   1. Go to https://render.com")
        print(f"   2. Sign up/Login with GitHub")
        print(f"   3. Click 'New +' → 'Web Service'")
        print(f"   4. Connect your GitHub repository")
        print(f"   5. Select this repository")
        print(f"   6. Render will auto-detect Python")
        print(f"   7. Click 'Create Web Service'")
        
        print(f"\n⚙️  Configuration:")
        print(f"   - Build Command: pip install -r requirements.txt")
        print(f"   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT")
        print(f"   - Environment: Python 3.9")
        
        print(f"\n🔗 After Deployment:")
        print(f"   - Your API will be available at: https://your-app-name.onrender.com")
        print(f"   - Swagger UI: https://your-app-name.onrender.com/docs")
        print(f"   - Health Check: https://your-app-name.onrender.com/health")
        
        print(f"\n💡 Tips:")
        print(f"   - Free tier has cold starts (first request may be slow)")
        print(f"   - Update the server URLs in main.py after deployment")
        print(f"   - Consider upgrading to paid plan for better performance")
        
    except Exception as e:
        print(f"❌ Error creating deployment files: {e}")

if __name__ == "__main__":
    main() 