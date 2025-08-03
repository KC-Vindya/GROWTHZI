# AI Social Media Manager Backend

A comprehensive Flask backend system for an AI agent that creates and manages Facebook content for businesses. The system simulates the capabilities of a smart social media manager by understanding businesses, staying updated on industry trends, and generating lead-oriented posts.

## Features

### 1. Business Understanding API
- **Input**: Website URL of a business (e.g., gym, salon, cafe)
- **Output**: Structured business profile (name, industry, services, tone of voice)
- **Implementation**: Scrapes/parses homepage and extracts basic business context

### 2. Industry News Analyzer API
- **Input**: Industry name or keywords
- **Output**: List of 3–5 current headlines or insights related to the industry
- **Implementation**: Uses mock data for demo purposes (can be extended with real RSS feeds)

### 3. Content Generator API
- **Input**: Business profile, industry news, post preferences
- **Output**: List of ready-to-publish post captions (3–5 per week)
- **Content Types**: Promotional offers, business tips, industry insights, seasonal greetings

### 4. Weekly Planner API
- **Input**: Post frequency, preferred days
- **Output**: Weekly schedule with post content mapped to specific days

### 5. Preview & Edit API
- **GET**: Retrieve all scheduled posts for a week
- **PUT**: Update post content before publication
- **DELETE**: Remove any scheduled post

### 6. Facebook Page Connection
- Simulates 1-click Facebook setup
- Returns mock token or status

### 7. Testing Flow with Real FB Page
- Connect Facebook page
- Generate post content using scraped website data
- Preview/edit posts
- Publish to connected FB page
- Show response and FB post link

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd ai-social-media-manager
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Documentation

### Health Check
```
GET /api/health
```
Returns system status and statistics.

### 1. Business Understanding API
```
POST /api/business/analyze
Content-Type: application/json

{
  "website_url": "https://example.com"
}
```

**Response:**
```json
{
  "business_id": "business_1234567890",
  "profile": {
    "name": "Example Business",
    "industry": "retail",
    "services": ["Consulting", "Training", "Support"],
    "tone_of_voice": "professional",
    "website_url": "https://example.com"
  },
  "message": "Business profile created successfully"
}
```

### 2. Industry News Analyzer API
```
POST /api/news/industry
Content-Type: application/json

{
  "industry": "gym"
}
```

**Response:**
```json
{
  "industry": "gym",
  "news": [
    "New Fitness Trends for 2024: HIIT and Functional Training",
    "How to Build Muscle Mass: Expert Tips and Techniques",
    "The Benefits of Morning Workouts for Mental Health"
  ],
  "count": 3
}
```

### 3. Content Generator API
```
POST /api/content/generate
Content-Type: application/json

{
  "business_id": "business_1234567890",
  "preferences": {
    "tone": "professional",
    "post_type": "tip",
    "frequency": 3
  }
}
```

**Response:**
```json
{
  "business_id": "business_1234567890",
  "content": [
    "💡 Pro tip: Regular maintenance saves money in the long run #ProfessionalAdvice #retail",
    "🔍 Expert insight: Quality over quantity always pays off #BusinessTips #retail",
    "📚 Industry knowledge: Building relationships with customers is key to success #ExpertAdvice #retail"
  ],
  "count": 3
}
```

### 4. Weekly Planner API
```
POST /api/schedule/weekly
Content-Type: application/json

{
  "business_id": "business_1234567890",
  "frequency": 3,
  "preferred_days": ["Monday", "Wednesday", "Friday"]
}
```

**Response:**
```json
{
  "business_id": "business_1234567890",
  "schedule": [
    {
      "id": "post_business_1234567890_0_1234567890",
      "content": "💡 Pro tip: Regular maintenance saves money in the long run #ProfessionalAdvice #retail",
      "scheduled_date": "2024-01-15",
      "day_name": "Monday"
    }
  ],
  "frequency": 3
}
```

### 5. Preview & Edit API

#### Get Weekly Posts
```
GET /api/posts/weekly/{business_id}
```

#### Update Post
```
PUT /api/posts/{post_id}
Content-Type: application/json

{
  "content": "Updated post content here"
}
```

#### Delete Post
```
DELETE /api/posts/{post_id}
```

### 6. Facebook Connection API
```
POST /api/facebook/connect
Content-Type: application/json

{
  "page_name": "My Business Page",
  "access_token": "mock_token_12345"
}
```

**Response:**
```json
{
  "page_id": "fb_page_1234567890",
  "page_name": "My Business Page",
  "status": "connected",
  "message": "Facebook page connected successfully"
}
```

### 7. Publish to Facebook API
```
POST /api/facebook/publish/{post_id}
```

**Response:**
```json
{
  "post_id": "post_business_1234567890_0_1234567890",
  "facebook_post_id": "fb_post_1234567890",
  "facebook_url": "https://www.facebook.com/posts/fb_post_1234567890",
  "status": "published",
  "message": "Post published to Facebook successfully"
}
```

## Usage Examples

### Complete Workflow Example

1. **Analyze a business website:**
```bash
curl -X POST http://localhost:5000/api/business/analyze \
  -H "Content-Type: application/json" \
  -d '{"website_url": "https://example.com"}'
```

2. **Get industry news:**
```bash
curl -X POST http://localhost:5000/api/news/industry \
  -H "Content-Type: application/json" \
  -d '{"industry": "gym"}'
```

3. **Generate content:**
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

4. **Create weekly schedule:**
```bash
curl -X POST http://localhost:5000/api/schedule/weekly \
  -H "Content-Type: application/json" \
  -d '{
    "business_id": "business_1234567890",
    "frequency": 3,
    "preferred_days": ["Monday", "Wednesday", "Friday"]
  }'
```

5. **Connect Facebook page:**
```bash
curl -X POST http://localhost:5000/api/facebook/connect \
  -H "Content-Type: application/json" \
  -d '{
    "page_name": "My Business Page",
    "access_token": "mock_token_12345"
  }'
```

6. **Publish to Facebook:**
```bash
curl -X POST http://localhost:5000/api/facebook/publish/post_business_1234567890_0_1234567890
```

## Supported Industries

The system currently supports the following industries with specialized content generation:

- **Gym/Fitness**: Workout tips, nutrition advice, fitness trends
- **Salon/Beauty**: Hair care tips, beauty trends, styling advice
- **Cafe/Restaurant**: Coffee trends, menu updates, atmosphere tips
- **Retail**: Customer service, inventory management, promotions
- **Healthcare**: Patient care, medical tips, wellness advice
- **Automotive**: Maintenance tips, service updates, car care

## Content Types

### Post Types
- **Promo**: Promotional offers and special deals
- **Tip**: Educational content and industry insights
- **Update**: Business announcements and news

### Tone Options
- **Professional**: Formal, business-focused content
- **Friendly**: Warm, approachable tone
- **Casual**: Relaxed, informal style
- **Witty**: Humorous, clever content

## Technical Details

### Architecture
- **Backend**: Python + Flask
- **CORS**: Enabled for frontend access
- **Storage**: In-memory storage for demo (can be extended to database)
- **Web Scraping**: BeautifulSoup for website parsing
- **Content Generation**: Template-based with randomization

### Extensibility
The system is designed to be modular and scalable:
- Easy to add new industries
- Simple to extend content templates
- Can integrate with real RSS feeds
- Database integration ready
- Real Facebook API integration possible

## Testing

### Health Check
```bash
curl http://localhost:5000/api/health
```

### Validation Criteria
1. Go to the test Facebook Page
2. Ensure the post appears as expected
3. Content should match the tone, industry, and timing set in the backend

## Future Enhancements

1. **Database Integration**: Replace in-memory storage with PostgreSQL/MongoDB
2. **Real Facebook API**: Integrate with actual Facebook Graph API
3. **Real RSS Feeds**: Connect to actual news sources
4. **Image Generation**: Add AI-powered image generation for posts
5. **Analytics**: Track post performance and engagement
6. **Scheduling**: Add actual scheduling functionality
7. **Multi-platform**: Extend to Instagram, Twitter, LinkedIn

## License


This project is licensed under the MIT License. 
