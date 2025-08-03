# Manual Installation Guide

If you're experiencing issues with the automated installers, follow this manual installation guide.

## Step 1: Check Python Version

```bash
python --version
```

Make sure you have Python 3.7 or higher.

## Step 2: Upgrade pip

```bash
python -m pip install --upgrade pip
```

## Step 3: Install Dependencies One by One

Install each dependency separately to identify any issues:

```bash
# Core web framework
pip install Flask==2.3.3

# CORS support
pip install Flask-CORS==4.0.0

# HTTP requests
pip install requests==2.31.0

# HTML parsing
pip install beautifulsoup4==4.12.2

# HTML5 parser (alternative to lxml)
pip install html5lib==1.1
```

## Step 4: Test Installation

Run the minimal test script:

```bash
python test_minimal.py
```

This will test:
- ✅ Flask import
- ✅ Requests import  
- ✅ BeautifulSoup import
- ✅ CORS import
- ✅ HTTP requests functionality
- ✅ HTML parsing functionality
- ✅ Flask app creation

## Step 5: Test the App

If all tests pass, try running the app:

```bash
python app.py
```

## Troubleshooting

### If Flask fails to install:
```bash
# Try alternative installation
pip install --user Flask==2.3.3
```

### If requests fails to install:
```bash
# Try alternative installation
pip install --user requests==2.31.0
```

### If BeautifulSoup fails to install:
```bash
# Try without html5lib
pip install beautifulsoup4==4.12.2
```

### If you get encoding errors:
```bash
# Set environment variable
set PYTHONIOENCODING=utf-8
```

### If you get permission errors:
```bash
# Use --user flag
pip install --user Flask==2.3.3 Flask-CORS==4.0.0 requests==2.31.0 beautifulsoup4==4.12.2 html5lib==1.1
```

## Alternative: Use Virtual Environment

If you're still having issues, try using a virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install Flask==2.3.3 Flask-CORS==4.0.0 requests==2.31.0 beautifulsoup4==4.12.2 html5lib==1.1

# Test
python test_minimal.py
```

## What Each Package Does

- **Flask**: Web framework for the API
- **Flask-CORS**: Allows frontend to access the API
- **requests**: Makes HTTP requests for web scraping
- **beautifulsoup4**: Parses HTML from websites
- **html5lib**: HTML parser (alternative to lxml)

## Success Indicators

You know it's working when:

1. `python test_minimal.py` shows "SUCCESS: All tests passed!"
2. `python app.py` starts without errors
3. You can access `http://localhost:5000/api/health` in your browser

## Next Steps

Once installation is successful:

1. Run the app: `python app.py`
2. Test the API: `python test_api.py`
3. Use the frontend: Open `frontend.html` in your browser
4. Check health: Visit `http://localhost:5000/api/health` 