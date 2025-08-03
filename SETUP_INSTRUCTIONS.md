# AI Social Media Manager - Setup Instructions

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)
- Git (for cloning the repository)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd ai-social-media-manager
```

### Step 2: Install Dependencies

#### Option A: Automatic Installation (Recommended)
```bash
python install_simple.py
```

#### Option B: Manual Installation
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install Flask==2.3.3
pip install Flask-CORS==4.0.0
pip install requests==2.31.0
pip install beautifulsoup4==4.12.2
pip install html5lib==1.1
```

#### Option C: Virtual Environment (Recommended for Production)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Test Installation
```bash
python test_minimal.py
```

### Step 4: Start the Server
```bash
python app.py
```

The server will start on `http://localhost:5000`

### Step 5: Access the Application

#### Web Interface
Open `frontend.html` in your browser for the beautiful web interface.

#### API Testing
- Use the provided Postman collection: `AI_Social_Media_Manager.postman_collection.json`
- Or run the test script: `python test_api.py`

## 🔧 Configuration

### Environment Variables (Optional)
```bash
# Set Flask environment
set FLASK_ENV=development  # Windows
export FLASK_ENV=development  # macOS/Linux

# Set encoding (if needed)
set PYTHONIOENCODING=utf-8  # Windows
export PYTHONIOENCODING=utf-8  # macOS/Linux
```

### Port Configuration
The default port is 5000. To change it, modify `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  # Change port here
```

## 📁 Project Structure

```
ai-social-media-manager/
├── app.py                          # Main Flask application
├── requirements.txt                 # Python dependencies
├── frontend.html                   # Web interface
├── test_api.py                     # Complete API test suite
├── test_minimal.py                 # Minimal functionality tests
├── install_simple.py               # Simple installation script
├── install_windows.py              # Windows-specific installer
├── MANUAL_INSTALL.md              # Manual installation guide
├── AI_Social_Media_Manager.postman_collection.json  # Postman collection
├── README.md                       # Comprehensive documentation
├── QUICK_START.md                 # Quick start guide
└── RUNNING_STATUS.md              # Current system status
```

## 🧪 Testing

### Run All Tests
```bash
python test_api.py
```

### Test Individual Components
```bash
# Test core functionality
python test_minimal.py

# Test specific API endpoints
curl http://localhost:5000/api/health
```

### Postman Collection
1. Import `AI_Social_Media_Manager.postman_collection.json` into Postman
2. Set the base URL variable to `http://localhost:5000`
3. Run the collection to test all endpoints

## 🎯 API Endpoints

### Health Check
- **GET** `/api/health` - System status

### Business Analysis
- **POST** `/api/business/analyze` - Analyze business website

### Industry News
- **POST** `/api/news/industry` - Get industry-specific news

### Content Generation
- **POST** `/api/content/generate` - Generate social media content

### Weekly Schedule
- **POST** `/api/schedule/weekly` - Create weekly posting schedule

### Post Management
- **GET** `/api/posts/weekly/{business_id}` - Get weekly posts
- **PUT** `/api/posts/{post_id}` - Update post
- **DELETE** `/api/posts/{post_id}` - Delete post

### Facebook Integration
- **POST** `/api/facebook/connect` - Connect Facebook page
- **POST** `/api/facebook/publish/{post_id}` - Publish to Facebook

## 🔍 Troubleshooting

### Common Issues

#### 1. Port Already in Use
```bash
# Find process using port 5000
netstat -ano | findstr :5000  # Windows
lsof -i :5000  # macOS/Linux

# Kill the process or change port in app.py
```

#### 2. Import Errors
```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

#### 3. CORS Issues
The application includes CORS headers. If you encounter issues:
```python
# In app.py, ensure CORS is enabled
from flask_cors import CORS
CORS(app)
```

#### 4. Windows Installation Issues
```bash
# Use Windows-specific installer
python install_windows.py

# Or install with --user flag
pip install --user Flask==2.3.3 Flask-CORS==4.0.0 requests==2.31.0 beautifulsoup4==4.12.2 html5lib==1.1
```

### Performance Optimization

#### For Production Deployment
1. Use a production WSGI server (Gunicorn, uWSGI)
2. Set up a reverse proxy (Nginx, Apache)
3. Use environment variables for configuration
4. Implement proper logging
5. Add database for persistent storage

## 📊 Monitoring

### Health Check
```bash
curl http://localhost:5000/api/health
```

### System Statistics
The health endpoint returns:
- Server status
- Number of businesses analyzed
- Number of scheduled posts
- Number of connected Facebook pages

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
1. Set up a production server
2. Install dependencies in virtual environment
3. Use a production WSGI server
4. Configure reverse proxy
5. Set up monitoring and logging

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Run `python test_minimal.py` to identify problems
3. Review the logs in the console
4. Check the API documentation in `README.md`

## ✅ Verification

To verify everything is working:

1. **Start the server**: `python app.py`
2. **Check health**: `curl http://localhost:5000/api/health`
3. **Test APIs**: `python test_api.py`
4. **Open frontend**: Open `frontend.html` in browser
5. **Import Postman collection**: Test all endpoints

All tests should pass and the system should be fully operational! 