#!/usr/bin/env python3
"""
Generate OpenAPI specification for the Diabetes Prediction API
"""

import json
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import app

def generate_openapi_spec():
    """Generate OpenAPI specification and save it to a file"""
    
    print("🔧 Generating OpenAPI specification...")
    
    # Get the OpenAPI schema
    openapi_schema = app.openapi()
    
    # Save to JSON file
    output_file = "openapi.json"
    with open(output_file, "w") as f:
        json.dump(openapi_schema, f, indent=2)
    
    print(f"✅ OpenAPI specification saved to: {output_file}")
    print(f"📊 API Info:")
    print(f"   - Title: {openapi_schema['info']['title']}")
    print(f"   - Version: {openapi_schema['info']['version']}")
    print(f"   - Endpoints: {len(openapi_schema['paths'])}")
    print(f"   - Tags: {len(openapi_schema['tags'])}")
    
    # Print available endpoints
    print(f"\n🔗 Available Endpoints:")
    for path, methods in openapi_schema['paths'].items():
        for method in methods.keys():
            print(f"   - {method.upper()} {path}")
    
    return output_file

def generate_yaml_spec():
    """Generate OpenAPI specification in YAML format"""
    try:
        import yaml
        
        print("🔧 Generating OpenAPI specification in YAML...")
        
        # Get the OpenAPI schema
        openapi_schema = app.openapi()
        
        # Save to YAML file
        output_file = "openapi.yaml"
        with open(output_file, "w") as f:
            yaml.dump(openapi_schema, f, default_flow_style=False, sort_keys=False)
        
        print(f"✅ OpenAPI specification (YAML) saved to: {output_file}")
        return output_file
        
    except ImportError:
        print("⚠️  PyYAML not installed. Install with: pip install pyyaml")
        return None

def main():
    """Main function"""
    print("🚀 Diabetes Prediction API - OpenAPI Generator")
    print("=" * 50)
    
    try:
        # Generate JSON specification
        json_file = generate_openapi_spec()
        
        # Generate YAML specification
        yaml_file = generate_yaml_spec()
        
        print("\n📚 Documentation URLs:")
        print(f"   - Swagger UI: http://localhost:8000/docs")
        print(f"   - ReDoc: http://localhost:8000/redoc")
        print(f"   - OpenAPI JSON: http://localhost:8000/openapi.json")
        
        print(f"\n💾 Generated Files:")
        print(f"   - {json_file}")
        if yaml_file:
            print(f"   - {yaml_file}")
        
        print(f"\n🎯 Next Steps:")
        print(f"   1. Start the server: python main.py")
        print(f"   2. View Swagger UI: http://localhost:8000/docs")
        print(f"   3. Use the OpenAPI spec with external tools")
        
    except Exception as e:
        print(f"❌ Error generating OpenAPI specification: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 