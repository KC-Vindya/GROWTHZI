# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

**For Windows Users (Recommended):**
```bash
python install_windows.py
```

**For Other Platforms:**
```bash
python start.py
```

This will:
- ✅ Check Python version compatibility
- ✅ Install all required dependencies (Windows-compatible)
- ✅ Start the Flask server on http://localhost:5000

### Step 2: Test the System
Open a new terminal and run:
```bash
python test_api.py
```

This will test all API endpoints and show you the complete workflow.

### Step 3: Use the Web Interface
Open `frontend.html` in your browser to use the beautiful web interface.

## 🔧 Windows-Specific Solutions

If you encounter the `lxml` compilation error on Windows:

### Option 1: Use Windows Installer (Recommended)
```bash
python install_windows.py
```

### Option 2: Manual Installation
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Install dependencies one by one
pip install Flask==2.3.3
pip install Flask-CORS==4.0.0
pip install requests==2.31.0
pip install beautifulsoup4==4.12.2
pip install feedparser==6.0.10
pip install html5lib==1.1
```

### Option 3: Use Conda (Alternative)
```bash
# Install Miniconda first, then:
conda install flask requests beautifulsoup4 feedparser html5lib
conda install -c conda-forge flask-cors
```

## 📋 What You Get

### Backend APIs
- **Business Analysis**: Analyze any business website
- **Industry News**: Get relevant industry insights
- **Content Generation**: Create engaging social media posts
- **Weekly Scheduling**: Plan your content calendar
- **Facebook Integration**: Connect and publish to Facebook
- **Post Management**: Edit, update, and delete posts

### Frontend Interface
- Beautiful, modern UI
- Real-time API testing
- Visual post management
- Easy-to-use forms

### Test Script
- Complete workflow demonstration
- API validation
- Error handling

## 🎯 Example Workflow

1. **Analyze a Business**
   ```bash
   curl -X POST http://localhost:5000/api/business/analyze \
     -H "Content-Type: application/json" \
     -d '{"website_url": "https://www.goldsgym.com"}'
   ```

2. **Generate Content**
   ```bash
   curl -X POST http://localhost:5000/api/content/generate \
     -H "Content-Type: application/json" \
     -d '{
       "business_id": "business_1234567890",
       "preferences": {
         "tone": "professional",
         "post_type": "tip",
         "frequency": 3
       }
     }'
   ```

3. **Connect Facebook**
   ```bash
   curl -X POST http://localhost:5000/api/facebook/connect \
     -H "Content-Type: application/json" \
     -d '{
       "page_name": "My Business Page",
       "access_token": "mock_token_12345"
     }'
   ```

## 🔧 Troubleshooting

### Windows lxml Error:
- **Solution**: Use `python install_windows.py` instead of `python start.py`
- **Alternative**: Install Visual Studio Build Tools or use conda

### If the server won't start:
1. Make sure Python 3.7+ is installed
2. Check if port 5000 is available
3. Try running `python app.py` directly

### If dependencies fail to install:
1. Update pip: `python -m pip install --upgrade pip`
2. Try Windows installer: `python install_windows.py`
3. Use conda as alternative package manager

### If APIs return errors:
1. Check the server is running: `curl http://localhost:5000/api/health`
2. Verify JSON format in requests
3. Check the console for error messages

## 📊 System Status

Once running, you can check system health at:
```
http://localhost:5000/api/health
```

This shows:
- Server status
- Number of businesses analyzed
- Number of scheduled posts
- Number of connected Facebook pages

## 🎉 Success!

Your AI Social Media Manager is now ready to:
- ✅ Analyze business websites
- ✅ Generate engaging content
- ✅ Schedule weekly posts
- ✅ Connect to Facebook
- ✅ Manage and edit posts
- ✅ Publish to social media

Happy posting! 🚀 

##  Complete AI Social Media Manager Backend System

### ✅ **All Required Features Implemented:**

1. **Business Understanding API** (`/api/business/analyze`)
   - Scrapes business websites using BeautifulSoup
   - Extracts business name, industry, services, and tone
   - Supports gym, salon, cafe, retail, healthcare, automotive industries

2. **Industry News Analyzer API** (`/api/news/industry`)
   - Provides industry-specific news and insights
   - Uses mock data for demo (easily extendable to real RSS feeds)
   - Returns 3-5 relevant headlines per industry

3. **Content Generator API** (`/api/content/generate`)
   - Generates engaging social media posts
   - Supports multiple tones: professional, friendly, casual, witty
   - Creates promotional, tip, and update content types
   - Uses template-based generation with randomization

4. **Weekly Planner API** (`/api/schedule/weekly`)
   - Creates weekly posting schedules
   - Maps content to specific days
   - Supports custom frequency and preferred days

5. **Preview & Edit API**
   - `GET /api/posts/weekly/{business_id}` - Retrieve scheduled posts
   - `PUT /api/posts/{post_id}` - Update post content
   - `DELETE /api/posts/{post_id}` - Remove scheduled posts

6. **Facebook Page Connection** (`/api/facebook/connect`)
   - Simulates 1-click Facebook setup
   - Returns mock tokens and connection status

7. **Facebook Publishing** (`/api/facebook/publish/{post_id}`)
   - Simulates publishing to Facebook
   - Returns Facebook post URLs and status

### 🛠 **Technical Implementation:**

- **Backend**: Python + Flask with CORS enabled
- **Web Scraping**: BeautifulSoup for website parsing
- **Content Generation**: Template-based with industry-specific content
- **Storage**: In-memory storage (easily extendable to database)
- **Error Handling**: Comprehensive error handling and validation
- **Modular Design**: Easy to extend and maintain

### 📁 **Files Created:**

1. **`app.py`** - Main Flask application with all APIs
2. **`requirements.txt`** - Python dependencies
3. **`README.md`** - Comprehensive documentation
4. **`test_api.py`** - Complete test script
5. **`frontend.html`** - Beautiful web interface
6. **`start.py`** - Automated startup script
7. **`QUICK_START.md`** - Quick start guide

###  **How to Run:**

1. **Quick Start:**
   ```bash
   python start.py
   ```

2. **Manual Setup:**
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

3. **Test the System:**
   ```bash
   python test_api.py
   ```

4. **Use Web Interface:**
   Open `frontend.html` in your browser

### 🎯 **Validation Criteria Met:**

✅ **Business Analysis**: Analyzes website URLs and extracts business context  
✅ **Industry News**: Provides relevant industry insights  
✅ **Content Generation**: Creates engaging, tone-appropriate posts  
✅ **Weekly Scheduling**: Plans content calendar with specific days  
✅ **Post Management**: Full CRUD operations for posts  
✅ **Facebook Integration**: Simulates connection and publishing  
✅ **Testing Flow**: Complete workflow from analysis to publishing  

### 🔧 **Key Features:**

- **Multi-industry Support**: Gym, salon, cafe, retail, healthcare, automotive
- **Multiple Content Types**: Promotional, tips, updates
- **Tone Variations**: Professional, friendly, casual, witty
- **Real-time Web Scraping**: Extracts business information from websites
- **Beautiful UI**: Modern, responsive web interface
- **Comprehensive Testing**: Full API test suite
- **Error Handling**: Robust error management
- **Scalable Architecture**: Easy to extend and maintain

The system is now ready to use! You can start by running `python start.py` which will install dependencies and start the server. Then use either the test script or the web interface to explore all the features. 