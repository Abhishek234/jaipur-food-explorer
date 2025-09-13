#!/usr/bin/env python3
"""
Deployment helper script for Jaipur Food Explorer
"""
import os
import subprocess
import sys

def check_requirements():
    """Check if all required files exist"""
    required_files = [
        'app.py',
        'requirements.txt', 
        'Procfile',
        'runtime.txt',
        'jaipur_food.csv',
        'templates/index.html',
        'static/script.js'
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
    
    print("✅ All required files present")
    return True

def test_local():
    """Test the app locally with gunicorn"""
    print("🧪 Testing app locally...")
    
    try:
        # Install gunicorn if not present
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'gunicorn'], 
                      check=True, capture_output=True)
        
        # Test with gunicorn
        print("Starting local server with gunicorn...")
        print("Visit: http://localhost:8000")
        print("Press Ctrl+C to stop")
        
        subprocess.run(['gunicorn', '--bind', '0.0.0.0:8000', 'app:app'])
        
    except KeyboardInterrupt:
        print("\n✅ Local test completed")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error testing locally: {e}")
        return False
    
    return True

def main():
    print("🚀 Jaipur Food Explorer - Deployment Helper")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Test locally
    print("\n1. Testing locally...")
    test_local()
    
    print("\n2. Ready for deployment!")
    print("\nNext steps:")
    print("1. Push code to GitHub")
    print("2. Connect to Render/Railway")
    print("3. Deploy!")
    print("\nSee DEPLOYMENT_GUIDE.md for detailed instructions")

if __name__ == "__main__":
    main()
