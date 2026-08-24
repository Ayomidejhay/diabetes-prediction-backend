#!/usr/bin/env python3
"""
Startup script for the Diabetes Prediction API
"""

import uvicorn
import os
import sys

def check_requirements():
    """Check if required files exist"""
    required_files = [
        'diabetes_logistic_regression_model.pkl',
        'main.py'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Error: Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        print("\nPlease make sure all required files are present in the current directory.")
        return False
    
    print("✅ All required files found!")
    return True

def main():
    """Main function to start the server"""
    print("🚀 Starting Diabetes Prediction API...")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Server configuration
    host = "0.0.0.0"
    port = 8000
    reload = True
    
    print(f"📡 Server will be available at: http://localhost:{port}")
    print(f"📚 API Documentation: http://localhost:{port}/docs")
    print(f"📖 Alternative Docs: http://localhost:{port}/redoc")
    print("=" * 50)
    print("Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Start the server
        uvicorn.run(
            "main:app",
            host=host,
            port=port,
            reload=reload,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 