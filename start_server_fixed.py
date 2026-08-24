#!/usr/bin/env python3
"""
Fixed server startup script for Diabetes Prediction API
Handles port conflicts and provides better error handling
"""

import os
import sys
import socket
import subprocess
import time

def check_port_available(port):
    """Check if a port is available"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('localhost', port))
            return True
        except OSError:
            return False

def find_available_port(start_port=8000, max_attempts=10):
    """Find an available port starting from start_port"""
    for port in range(start_port, start_port + max_attempts):
        if check_port_available(port):
            return port
    return None

def kill_process_on_port(port):
    """Kill process using the specified port"""
    try:
        # Find process using the port
        result = subprocess.run(
            f'netstat -ano | findstr :{port}',
            shell=True, capture_output=True, text=True
        )
        
        if result.stdout:
            # Extract PID from netstat output
            lines = result.stdout.strip().split('\n')
            for line in lines:
                if f':{port}' in line and 'LISTENING' in line:
                    parts = line.split()
                    if len(parts) >= 5:
                        pid = parts[-1]
                        # Kill the process
                        subprocess.run(f'taskkill /PID {pid} /F', shell=True)
                        print(f"✅ Killed process {pid} using port {port}")
                        time.sleep(1)  # Wait for port to be released
                        return True
    except Exception as e:
        print(f"⚠️  Could not kill process on port {port}: {e}")
    return False

def check_requirements():
    """Check if all required files exist"""
    required_files = [
        'main.py',
        'requirements.txt',
        'diabetes_logistic_regression_model.pkl'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    print("✅ All required files found")
    return True

def start_server(port=8000):
    """Start the FastAPI server"""
    print(f"🚀 Starting Diabetes Prediction API on port {port}")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        return False
    
    # Check if port is available
    if not check_port_available(port):
        print(f"⚠️  Port {port} is already in use")
        
        # Try to kill the process using the port
        if kill_process_on_port(port):
            print(f"🔄 Retrying on port {port}")
            time.sleep(2)
        else:
            # Find alternative port
            alt_port = find_available_port(port + 1)
            if alt_port:
                print(f"🔄 Using alternative port {alt_port}")
                port = alt_port
            else:
                print("❌ No available ports found")
                return False
    
    # Start the server
    try:
        print(f"🌐 Starting server on http://localhost:{port}")
        print(f"📚 Swagger UI: http://localhost:{port}/docs")
        print(f"📖 ReDoc: http://localhost:{port}/redoc")
        print(f"🔗 Health Check: http://localhost:{port}/health")
        print("\n" + "=" * 50)
        print("Press Ctrl+C to stop the server")
        print("=" * 50)
        
        # Start the server
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", str(port),
            "--reload"
        ])
        
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False
    
    return True

def main():
    """Main function"""
    print("🏥 Diabetes Prediction API - Fixed Server Startup")
    print("=" * 50)
    
    # Get port from command line or use default
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"❌ Invalid port number: {sys.argv[1]}")
            sys.exit(1)
    
    # Start the server
    success = start_server(port)
    
    if not success:
        print("\n❌ Failed to start server")
        print("💡 Try running: python start_server_fixed.py 8001")
        sys.exit(1)

if __name__ == "__main__":
    main() 