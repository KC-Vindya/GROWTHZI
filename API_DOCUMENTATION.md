# AI Social Media Manager - API Documentation

## 📋 Overview

The AI Social Media Manager provides a comprehensive REST API for analyzing businesses, generating content, and managing social media posts. All endpoints return JSON responses and use standard HTTP status codes.

**Base URL**: `http://localhost:5000`

## 🔧 Authentication

Currently, the API doesn't require authentication. All endpoints are publicly accessible for demonstration purposes.

## 📊 Response Format

All API responses follow this format:
```json
{
  "status": "success|error",
  "data": {...},
  "message": "Description of the response"
}
```

## 🎯 API Endpoints

### 1. Health Check

**GET** `/api/health`

Returns the current system status and statistics.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00.000000",
  "businesses_count": 2,
  "scheduled_posts_count": 5,
  "facebook_pages_count": 1
}
```

### 2. Business Analysis

**POST** `/api/business/analyze`

Analyzes a business website and extracts key information.

**Request Body:**
```json
{
  "website_url": "https://www.goldsgym.com"
}
```

**Response:**
```json
{
  "business_id": "business_1234567890",
  "profile": {
    "name": "Gold's Gym",
    "industry": "gym",
    "services": ["Fitness Training", "Personal Training", "Group Classes"],
    "tone_of_voice": "professional",
    "website_url": "https://www.goldsgym.com"
  },
  "message": "Business profile created successfully"
}
```

**Supported Industries:**
- `gym` - Fitness and health clubs
- `salon` - Beauty and hair salons
- `cafe` - Coffee shops and restaurants
- `retail` - Retail stores and shops
- `healthcare` - Medical and healthcare services
- `automotive` - Auto repair and dealerships

### 3. Industry News

**POST** `/api/news/industry`

Retrieves industry-specific news and insights.

**Request Body:**
```json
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

### 4. Content Generation

**POST** `/api/content/generate`

Generates social media content based on business profile and preferences.

**Request Body:**
```json
{
  "business_id": "business_1234567890",
  "preferences": {
    "tone": "professional",
    "post_type": "tip",
    "frequency": 3
  }
}
```

**Parameters:**
- `tone`: `professional|friendly|casual|witty`
- `post_type`: `tip|promo|update`
- `frequency`: Number of posts to generate (1-7)

**Response:**
```json
{
  "business_id": "business_1234567890",
  "content": [
    "💡 Pro tip: Regular maintenance saves money in the long run #ProfessionalAdvice #gym",
    "🔍 Expert insight: Quality over quantity always pays off #BusinessTips #gym",
    "📚 Industry knowledge: Building relationships with customers is key to success #ExpertAdvice #gym"
  ],
  "count": 3
}
```

### 5. Weekly Schedule

**POST** `/api/schedule/weekly`

Creates a weekly posting schedule for a business.

**Request Body:**
```json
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
      "content": "💡 Pro tip: Regular maintenance saves money in the long run #ProfessionalAdvice #gym",
      "scheduled_date": "2024-01-15",
      "day_name": "Monday"
    }
  ],
  "frequency": 3
}
```

### 6. Post Management

#### Get Weekly Posts

**GET** `/api/posts/weekly/{business_id}`

Retrieves all scheduled posts for a business.

**Response:**
```json
{
  "business_id": "business_1234567890",
  "posts": [
    {
      "id": "post_1234567890",
      "content": "Post content here",
      "scheduled_date": "2024-01-15",
      "post_type": "tip",
      "published": false,
      "facebook_post_id": null
    }
  ]
}
```

#### Update Post

**PUT** `/api/posts/{post_id}`

Updates the content of a scheduled post.

**Request Body:**
```json
{
  "content": "Updated post content here"
}
```

**Response:**
```json
{
  "message": "Post updated successfully",
  "post_id": "post_1234567890"
}
```

#### Delete Post

**DELETE** `/api/posts/{post_id}`

Deletes a scheduled post.

**Response:**
```json
{
  "message": "Post deleted successfully",
  "post_id": "post_1234567890"
}
```

### 7. Facebook Integration

#### Connect Facebook Page

**POST** `/api/facebook/connect`

Simulates connecting a Facebook page to the system.

**Request Body:**
```json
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

#### Publish to Facebook

**POST** `/api/facebook/publish/{post_id}`

Simulates publishing a post to Facebook.

**Response:**
```json
{
  "post_id": "post_1234567890",
  "facebook_post_id": "fb_post_1234567890",
  "facebook_url": "https://www.facebook.com/posts/fb_post_1234567890",
  "status": "published",
  "message": "Post published to Facebook successfully"
}
```

## 🔍 Error Handling

### HTTP Status Codes

- `200` - Success
- `400` - Bad Request (invalid parameters)
- `404` - Not Found (resource doesn't exist)
- `500` - Internal Server Error

### Error Response Format

```json
{
  "error": "Description of the error",
  "status_code": 400
}
```

### Common Error Scenarios

1. **Invalid Business ID**
   ```json
   {
     "error": "Valid business_id is required",
     "status_code": 400
   }
   ```

2. **Business Not Found**
   ```json
   {
     "error": "Business not found",
     "status_code": 404
   }
   ```

3. **Post Not Found**
   ```json
   {
     "error": "Post not found",
     "status_code": 404
   }
   ```

## 📝 Content Types

### Post Types

1. **Tip** - Educational content and industry insights
2. **Promo** - Promotional offers and special deals
3. **Update** - Business announcements and news

### Tone Options

1. **Professional** - Formal, business-focused content
2. **Friendly** - Warm, approachable tone
3. **Casual** - Relaxed, informal style
4. **Witty** - Humorous, clever content

## 🎨 Content Examples

### Professional Tone - Tip
```
💡 Pro tip: Regular maintenance saves money in the long run #ProfessionalAdvice #gym
```

### Friendly Tone - Promo
```
Hey friends! 🎉 Gold's Gym has something special for you: 20% off all services this week
```

### Casual Tone - Update
```
What's new at Gold's Gym? We're expanding our service hours! 😎
```

### Witty Tone - Tip
```
Mind = blown 🤯 Regular maintenance saves money in the long run #MindBlown #gym
```

## 🔧 Testing

### Using Postman

1. Import the provided Postman collection
2. Set the base URL variable to `http://localhost:5000`
3. Run the collection to test all endpoints

### Using curl

```bash
# Health check
curl http://localhost:5000/api/health

# Business analysis
curl -X POST http://localhost:5000/api/business/analyze \
  -H "Content-Type: application/json" \
  -d '{"website_url": "https://www.goldsgym.com"}'

# Content generation
curl -X POST http://localhost:5000/api/content/generate \
  -H "Content-Type: application/json" \
  -d '{"business_id": "business_123", "preferences": {"tone": "professional", "post_type": "tip", "frequency": 3}}'
```

### Using Python

```python
import requests

# Health check
response = requests.get('http://localhost:5000/api/health')
print(response.json())

# Business analysis
data = {"website_url": "https://www.goldsgym.com"}
response = requests.post('http://localhost:5000/api/business/analyze', json=data)
print(response.json())
```

## 📊 Rate Limiting

Currently, there are no rate limits implemented. For production use, consider implementing rate limiting to prevent abuse.

## 🔒 Security Considerations

For production deployment:

1. **Authentication**: Implement JWT or OAuth2 authentication
2. **Authorization**: Add role-based access control
3. **Input Validation**: Validate all input parameters
4. **CORS**: Configure CORS properly for your domain
5. **HTTPS**: Use HTTPS in production
6. **Rate Limiting**: Implement rate limiting
7. **Logging**: Add comprehensive logging

## 📞 Support

For API-related questions or issues:

1. Check the health endpoint: `GET /api/health`
2. Review the error messages in responses
3. Test with the provided Postman collection
4. Run the test suite: `python test_api.py`

## 🚀 Future Enhancements

Planned API improvements:

1. **Real Facebook Integration**: Connect to actual Facebook Graph API
2. **Database Integration**: Persistent storage for businesses and posts
3. **Analytics**: Track post performance and engagement
4. **Multi-platform**: Support for Instagram, Twitter, LinkedIn
5. **Image Generation**: AI-powered image generation for posts
6. **Scheduling**: Real-time scheduling and automation 