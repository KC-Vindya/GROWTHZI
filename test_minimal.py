#!/usr/bin/env python3
"""
Minimal test script to check what's working
"""

import sys

def test_imports():
    """Test basic imports"""
    print("Testing imports...")
    
    # Test Flask
    try:
        import flask
        print("PASS: Flask imported successfully")
    except Exception as e:
        print(f"FAIL: Flask import failed - {e}")
        return False
    
    # Test requests
    try:
        import requests
        print("PASS: Requests imported successfully")
    except Exception as e:
        print(f"FAIL: Requests import failed - {e}")
        return False
    
    # Test BeautifulSoup
    try:
        from bs4 import BeautifulSoup
        print("PASS: BeautifulSoup imported successfully")
    except Exception as e:
        print(f"FAIL: BeautifulSoup import failed - {e}")
        return False
    
    # Test CORS
    try:
        from flask_cors import CORS
        print("PASS: Flask-CORS imported successfully")
    except Exception as e:
        print(f"FAIL: Flask-CORS import failed - {e}")
        return False
    
    return True

def test_basic_functionality():
    """Test basic functionality"""
    print("\nTesting basic functionality...")
    
    # Test requests
    try:
        import requests
        response = requests.get("https://httpbin.org/get", timeout=5)
        print("PASS: HTTP requests working")
    except Exception as e:
        print(f"FAIL: HTTP requests failed - {e}")
        return False
    
    # Test BeautifulSoup
    try:
        from bs4 import BeautifulSoup
        html = "<html><body><h1>Test</h1></body></html>"
        soup = BeautifulSoup(html, 'html.parser')
        title = soup.find('h1')
        if title and title.text == "Test":
            print("PASS: BeautifulSoup working")
        else:
            print("FAIL: BeautifulSoup not working correctly")
            return False
    except Exception as e:
        print(f"FAIL: BeautifulSoup failed - {e}")
        return False
    
    return True

def test_app_creation():
    """Test if we can create a basic Flask app"""
    print("\nTesting Flask app creation...")
    
    try:
        from flask import Flask
        from flask_cors import CORS
        
        app = Flask(__name__)
        CORS(app)
        
        @app.route('/test')
        def test():
            return {"status": "ok"}
        
        print("PASS: Flask app created successfully")
        return True
    except Exception as e:
        print(f"FAIL: Flask app creation failed - {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("MINIMAL TEST SCRIPT")
    print("=" * 50)
    
    all_passed = True
    
    # Test imports
    if not test_imports():
        all_passed = False
    
    # Test basic functionality
    if not test_basic_functionality():
        all_passed = False
    
    # Test app creation
    if not test_app_creation():
        all_passed = False
    
    print("\n" + "=" * 50)
    if all_passed:
        print("SUCCESS: All tests passed!")
        print("The system should work correctly.")
    else:
        print("FAILURE: Some tests failed.")
        print("Check the errors above for details.")
    print("=" * 50)

if __name__ == "__main__":
    main() 