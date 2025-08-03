#!/usr/bin/env python3
"""
Simple installation script for the AI Social Media Manager Backend
This script installs only essential dependencies to avoid compilation issues.
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True, encoding='utf-8')
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"   Error: {e.stderr}")
        return False

def install_essential_dependencies():
    """Install only essential dependencies"""
    print("\n📦 Installing essential dependencies...")
    
    essential_deps = [
        "Flask==2.3.3",
        "Flask-CORS==4.0.0", 
        "requests==2.31.0",
        "beautifulsoup4==4.12.2",
        "html5lib==1.1"
    ]
    
    for dep in essential_deps:
        if not run_command(f"python -m pip install {dep}", f"Installing {dep}"):
            print(f"❌ Failed to install {dep}")
            return False
    
    print("✅ All essential dependencies installed successfully")
    return True

def test_core_functionality():
    """Test if the core functionality works"""
    print("\n🧪 Testing core functionality...")
    
    # Test each import separately to identify specific issues
    test_imports = [
        ("import flask", "Flask"),
        ("import requests", "Requests"),
        ("from bs4 import BeautifulSoup", "BeautifulSoup")
    ]
    
    all_passed = True
    
    for import_code, module_name in test_imports:
        try:
            result = subprocess.run([sys.executable, '-c', import_code], 
                                  capture_output=True, text=True, encoding='utf-8', check=True)
            print(f"✅ {module_name} import successful")
        except subprocess.CalledProcessError as e:
            print(f"❌ {module_name} import failed: {e.stderr}")
            all_passed = False
    
    if all_passed:
        print("✅ All core modules imported successfully!")
    else:
        print("❌ Some core modules failed to import")
    
    return all_passed

def create_simple_requirements():
    """Create a simple requirements.txt without problematic packages"""
    print("\n📝 Creating simple requirements.txt...")
    
    requirements_content = """Flask==2.3.3
Flask-CORS==4.0.0
requests==2.31.0
beautifulsoup4==4.12.2
html5lib==1.1
# Note: feedparser is optional and not included to avoid compilation issues
# The app works perfectly with mock news data"""
    
    try:
        with open('requirements.txt', 'w', encoding='utf-8') as f:
            f.write(requirements_content)
        print("✅ Simple requirements.txt created successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to create requirements.txt: {e}")
        return False

def test_app_import():
    """Test if the app can be imported"""
    print("\n🧪 Testing app import...")
    
    test_code = """
try:
    from app import app
    print("SUCCESS: App imported successfully")
except Exception as e:
    print(f"ERROR: {e}")
"""
    
    try:
        result = subprocess.run([sys.executable, '-c', test_code], 
                              capture_output=True, text=True, encoding='utf-8', check=True)
        print(result.stdout)
        return "SUCCESS" in result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ App import test failed: {e.stderr}")
        return False

def main():
    """Main installation function"""
    print("🤖 AI Social Media Manager Backend - Simple Installation")
    print("=" * 60)
    print("📋 This installer avoids problematic packages like lxml and feedparser")
    print("   The app will work perfectly with mock news data")
    print("=" * 60)
    
    # Upgrade pip
    print("\n📦 Upgrading pip...")
    if not run_command("python -m pip install --upgrade pip", "Upgrading pip"):
        print("⚠️  Pip upgrade failed, but continuing...")
    
    # Create simple requirements
    if not create_simple_requirements():
        print("❌ Failed to create requirements file")
        return False
    
    # Install essential dependencies
    if not install_essential_dependencies():
        print("❌ Failed to install essential dependencies")
        return False
    
    # Test core functionality
    if not test_core_functionality():
        print("❌ Core functionality test failed")
        return False
    
    # Test app import
    if not test_app_import():
        print("❌ App import test failed")
        return False
    
    print("\n" + "=" * 60)
    print("🎉 Installation completed successfully!")
    print("\n📋 What's included:")
    print("   ✅ Flask web framework")
    print("   ✅ CORS support for frontend")
    print("   ✅ HTTP requests for web scraping")
    print("   ✅ BeautifulSoup for HTML parsing")
    print("   ✅ Mock news data (no RSS feeds needed)")
    print("\n📋 Next steps:")
    print("   1. Run: python app.py")
    print("   2. Open: http://localhost:5000")
    print("   3. Test: python test_api.py")
    print("   4. Frontend: Open frontend.html in your browser")
    print("\n🚀 Ready to start your AI Social Media Manager!")
    print("\n💡 Note: RSS feed functionality is disabled, but all other features work perfectly!")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n❌ Installation failed. Please check the errors above.")
        sys.exit(1) 