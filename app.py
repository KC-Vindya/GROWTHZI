from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import json
import re
from datetime import datetime, timedelta
import random
from urllib.parse import urlparse
try:
    import feedparser
    FEEDPARSER_AVAILABLE = True
except ImportError:
    FEEDPARSER_AVAILABLE = False
    print("⚠️  Feedparser not available - using mock news data")
import time

app = Flask(__name__)
CORS(app)

# In-memory storage for demo purposes
business_profiles = {}
scheduled_posts = {}
facebook_pages = {}

class BusinessProfile:
    def __init__(self, name, industry, services, tone_of_voice, website_url):
        self.name = name
        self.industry = industry
        self.services = services
        self.tone_of_voice = tone_of_voice
        self.website_url = website_url

class ScheduledPost:
    def __init__(self, id, content, scheduled_date, post_type, business_id):
        self.id = id
        self.content = content
        self.scheduled_date = scheduled_date
        self.post_type = post_type
        self.business_id = business_id
        self.published = False
        self.facebook_post_id = None

def extract_business_info(url):
    """Extract business information from website URL"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')  # Using html.parser instead of lxml
        
        # Extract title
        title = soup.find('title')
        title_text = title.get_text() if title else "Unknown Business"
        
        # Extract meta description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        description = meta_desc.get('content') if meta_desc else ""
        
        # Try to find business name from various sources
        business_name = title_text.split('|')[0].split('-')[0].strip()
        
        # Determine industry based on keywords
        industry_keywords = {
            'gym': ['fitness', 'gym', 'workout', 'exercise', 'training'],
            'salon': ['salon', 'hair', 'beauty', 'spa', 'styling'],
            'cafe': ['cafe', 'coffee', 'restaurant', 'food', 'dining'],
            'retail': ['shop', 'store', 'retail', 'clothing', 'fashion'],
            'healthcare': ['medical', 'health', 'doctor', 'clinic', 'dental'],
            'automotive': ['car', 'auto', 'mechanic', 'dealership', 'service']
        }
        
        text_content = soup.get_text().lower()
        detected_industry = 'general'
        
        for industry, keywords in industry_keywords.items():
            if any(keyword in text_content for keyword in keywords):
                detected_industry = industry
                break
        
        # Extract services from common patterns
        services = []
        service_patterns = [
            r'our services?[:\s]*([^.]*)',
            r'what we offer[:\s]*([^.]*)',
            r'services? include[:\s]*([^.]*)'
        ]
        
        for pattern in service_patterns:
            matches = re.findall(pattern, text_content, re.IGNORECASE)
            if matches:
                services.extend([s.strip() for s in matches[0].split(',')])
        
        if not services:
            services = [f"{detected_industry.title()} Services"]
        
        # Determine tone based on industry and content
        tone_options = ['professional', 'friendly', 'casual', 'witty']
        tone = random.choice(tone_options)
        
        return {
            'name': business_name,
            'industry': detected_industry,
            'services': services[:5],  # Limit to 5 services
            'tone_of_voice': tone,
            'website_url': url
        }
        
    except Exception as e:
        return {
            'name': 'Unknown Business',
            'industry': 'general',
            'services': ['General Services'],
            'tone_of_voice': 'professional',
            'website_url': url
        }

def get_industry_news(industry):
    """Get industry news from various sources"""
    # Mock news data for demo purposes (works without feedparser)
    mock_news = {
        'gym': [
            'New Fitness Trends for 2024: HIIT and Functional Training',
            'How to Build Muscle Mass: Expert Tips and Techniques',
            'The Benefits of Morning Workouts for Mental Health',
            'Nutrition Guide for Pre and Post-Workout Meals',
            'Group Fitness Classes: Building Community Through Exercise'
        ],
        'salon': [
            'Latest Hair Color Trends for Spring 2024',
            'Sustainable Beauty Products: What Clients Are Looking For',
            'The Rise of Mobile Salon Services',
            'Skincare Routines for Different Skin Types',
            'Bridal Beauty: Complete Wedding Day Preparation'
        ],
        'cafe': [
            'Artisanal Coffee Trends: From Bean to Cup',
            'Plant-Based Menu Options: Meeting Customer Demands',
            'Creating the Perfect Cafe Atmosphere',
            'Seasonal Beverage Trends and Customer Preferences',
            'Local Sourcing: Building Community Through Coffee'
        ],
        'retail': [
            'E-commerce Integration: Brick-and-Mortar Success',
            'Customer Experience: The Key to Retail Success',
            'Inventory Management: Smart Solutions for Small Business',
            'Social Media Marketing for Retail Businesses',
            'Seasonal Promotions: Maximizing Sales Opportunities'
        ],
        'healthcare': [
            'Telemedicine: The Future of Healthcare Delivery',
            'Patient Communication: Building Trust and Relationships',
            'Healthcare Technology: Improving Patient Care',
            'Preventive Care: Educating Patients on Wellness',
            'Medical Practice Management: Efficiency and Growth'
        ],
        'automotive': [
            'Electric Vehicle Maintenance: New Service Opportunities',
            'Customer Service Excellence in Auto Repair',
            'Diagnostic Technology: Faster, More Accurate Repairs',
            'Preventive Maintenance: Building Customer Loyalty',
            'Hybrid Vehicle Services: Expanding Your Business'
        ]
    }
    
    industry_news = mock_news.get(industry, mock_news['retail'])
    return industry_news[:5]

def generate_content(business_profile, industry_news, preferences):
    """Generate social media content based on business profile and news"""
    
    tone = preferences.get('tone', 'professional')
    post_type = preferences.get('post_type', 'tip')
    frequency = preferences.get('frequency', 3)
    
    # Content templates based on tone and type
    templates = {
        'professional': {
            'promo': [
                "🚀 {business_name} is excited to announce our latest {service}! {offer_details}",
                "💼 Professional {service} services at {business_name}. {offer_details}",
                "📈 Boost your {industry} with our premium {service}. {offer_details}"
            ],
            'tip': [
                "💡 Pro tip: {tip_content} #ProfessionalAdvice #{industry}",
                "🔍 Expert insight: {tip_content} #BusinessTips #{industry}",
                "📚 Industry knowledge: {tip_content} #ExpertAdvice #{industry}"
            ],
            'update': [
                "📢 {business_name} update: {update_content}",
                "🔄 Latest developments at {business_name}: {update_content}",
                "📋 Important announcement: {update_content}"
            ]
        },
        'friendly': {
            'promo': [
                "Hey friends! 🎉 {business_name} has something special for you: {offer_details}",
                "We're so excited to share this with you! 💕 {offer_details}",
                "Your friends at {business_name} want to treat you! {offer_details}"
            ],
            'tip': [
                "Did you know? 🤔 {tip_content} #FunFact #{industry}",
                "Here's a little secret we love sharing! 💝 {tip_content}",
                "Quick tip from your {business_name} family! 💡 {tip_content}"
            ],
            'update': [
                "Guess what? 🎊 {business_name} has news: {update_content}",
                "We're thrilled to share: {update_content} 💫",
                "Big news from your {business_name} family! {update_content}"
            ]
        },
        'casual': {
            'promo': [
                "Yo! {business_name} is hooking you up with {offer_details} 😎",
                "Check this out! {business_name} has got you covered: {offer_details}",
                "Don't miss out! {business_name} is offering {offer_details}"
            ],
            'tip': [
                "Quick tip for ya: {tip_content} #LifeHack #{industry}",
                "Here's something cool: {tip_content} 😉",
                "Pro tip from {business_name}: {tip_content}"
            ],
            'update': [
                "What's new at {business_name}? {update_content}",
                "Update time! {business_name} is {update_content}",
                "News flash: {business_name} is {update_content}"
            ]
        },
        'witty': {
            'promo': [
                "Plot twist: {business_name} just made {offer_details} happen! 🎭",
                "Breaking news: {business_name} is being extra generous with {offer_details} 📰",
                "In a shocking turn of events: {business_name} offers {offer_details} 😱"
            ],
            'tip': [
                "Mind = blown 🤯 {tip_content} #MindBlown #{industry}",
                "Plot twist: {tip_content} 🎭 #UnexpectedWisdom",
                "Life hack alert! 🚨 {tip_content} #GameChanger"
            ],
            'update': [
                "Drumroll please... 🥁 {business_name} is {update_content}",
                "Plot twist: {business_name} just {update_content} 🎭",
                "Breaking: {business_name} is {update_content} 📢"
            ]
        }
    }
    
    # Content fillers
    offers = [
        "20% off all services this week",
        "Free consultation with any service",
        "Buy one, get one 50% off",
        "New customer special: 30% off first visit",
        "Weekend special: 25% off premium services"
    ]
    
    tips = [
        "Regular maintenance saves money in the long run",
        "Quality over quantity always pays off",
        "Building relationships with customers is key to success",
        "Stay updated with industry trends to stay competitive",
        "Customer feedback is your best marketing tool"
    ]
    
    updates = [
        "expanding our service hours",
        "introducing new premium services",
        "upgrading our facilities",
        "launching our loyalty program",
        "partnering with local businesses"
    ]
    
    # Generate content
    content_list = []
    selected_templates = templates[tone][post_type]
    
    for i in range(frequency):
        template = random.choice(selected_templates)
        
        if post_type == 'promo':
            offer = random.choice(offers)
            content = template.format(
                business_name=business_profile['name'],
                service=random.choice(business_profile['services']),
                offer_details=offer
            )
        elif post_type == 'tip':
            tip = random.choice(tips)
            content = template.format(
                business_name=business_profile['name'],
                tip_content=tip,
                industry=business_profile['industry']
            )
        else:  # update
            update = random.choice(updates)
            content = template.format(
                business_name=business_profile['name'],
                update_content=update
            )
        
        content_list.append(content)
    
    return content_list

def create_weekly_schedule(frequency, business_id, preferred_days=None):
    """Create a weekly schedule for posts"""
    if preferred_days is None:
        preferred_days = ['Monday', 'Wednesday', 'Friday']
    
    # Generate content for the week
    business_profile = business_profiles.get(business_id)
    if not business_profile:
        return []
    
    industry_news = get_industry_news(business_profile['industry'])
    
    # Generate content
    content_list = generate_content(
        business_profile, 
        industry_news, 
        {'tone': business_profile['tone_of_voice'], 'frequency': frequency}
    )
    
    # Create schedule
    schedule = []
    current_date = datetime.now()
    
    for i, content in enumerate(content_list):
        if i < len(preferred_days):
            day_name = preferred_days[i]
            # Calculate next occurrence of this day
            days_ahead = (list(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']).index(day_name) - current_date.weekday()) % 7
            if days_ahead == 0:
                days_ahead = 7
            scheduled_date = current_date + timedelta(days=days_ahead)
            
            post_id = f"post_{business_id}_{i}_{int(time.time())}"
            
            post = ScheduledPost(
                id=post_id,
                content=content,
                scheduled_date=scheduled_date.strftime('%Y-%m-%d'),
                post_type='tip',
                business_id=business_id
            )
            
            scheduled_posts[post_id] = post
            schedule.append({
                'id': post_id,
                'content': content,
                'scheduled_date': scheduled_date.strftime('%Y-%m-%d'),
                'day_name': day_name
            })
    
    return schedule

# API Endpoints

@app.route('/api/business/analyze', methods=['POST'])
def analyze_business():
    """Business Understanding API"""
    try:
        data = request.get_json()
        website_url = data.get('website_url')
        
        if not website_url:
            return jsonify({'error': 'Website URL is required'}), 400
        
        # Extract business information
        business_info = extract_business_info(website_url)
        
        # Store business profile
        business_id = f"business_{int(time.time())}"
        business_profiles[business_id] = business_info
        
        return jsonify({
            'business_id': business_id,
            'profile': business_info,
            'message': 'Business profile created successfully'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/news/industry', methods=['POST'])
def get_industry_news_api():
    """Industry News Analyzer API"""
    try:
        data = request.get_json()
        industry = data.get('industry', 'general')
        
        news = get_industry_news(industry)
        
        return jsonify({
            'industry': industry,
            'news': news,
            'count': len(news)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/content/generate', methods=['POST'])
def generate_content_api():
    """Content Generator API"""
    try:
        data = request.get_json()
        business_id = data.get('business_id')
        preferences = data.get('preferences', {})
        
        if not business_id or business_id not in business_profiles:
            return jsonify({'error': 'Valid business_id is required'}), 400
        
        business_profile = business_profiles[business_id]
        industry_news = get_industry_news(business_profile['industry'])
        
        content = generate_content(business_profile, industry_news, preferences)
        
        return jsonify({
            'business_id': business_id,
            'content': content,
            'count': len(content)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/schedule/weekly', methods=['POST'])
def create_weekly_schedule_api():
    """Weekly Planner API"""
    try:
        data = request.get_json()
        business_id = data.get('business_id')
        frequency = data.get('frequency', 3)
        preferred_days = data.get('preferred_days')
        
        if not business_id or business_id not in business_profiles:
            return jsonify({'error': 'Valid business_id is required'}), 400
        
        schedule = create_weekly_schedule(frequency, business_id, preferred_days)
        
        return jsonify({
            'business_id': business_id,
            'schedule': schedule,
            'frequency': frequency
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/weekly/<business_id>', methods=['GET'])
def get_weekly_posts(business_id):
    """Preview & Edit API - GET"""
    try:
        if business_id not in business_profiles:
            return jsonify({'error': 'Business not found'}), 404
        
        # Get all posts for this business
        business_posts = [
            {
                'id': post.id,
                'content': post.content,
                'scheduled_date': post.scheduled_date,
                'post_type': post.post_type,
                'published': post.published,
                'facebook_post_id': post.facebook_post_id
            }
            for post in scheduled_posts.values()
            if post.business_id == business_id
        ]
        
        return jsonify({
            'business_id': business_id,
            'posts': business_posts
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<post_id>', methods=['PUT'])
def update_post(post_id):
    """Preview & Edit API - PUT"""
    try:
        data = request.get_json()
        new_content = data.get('content')
        
        if post_id not in scheduled_posts:
            return jsonify({'error': 'Post not found'}), 404
        
        if not new_content:
            return jsonify({'error': 'Content is required'}), 400
        
        scheduled_posts[post_id].content = new_content
        
        return jsonify({
            'message': 'Post updated successfully',
            'post_id': post_id
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<post_id>', methods=['DELETE'])
def delete_post(post_id):
    """Preview & Edit API - DELETE"""
    try:
        if post_id not in scheduled_posts:
            return jsonify({'error': 'Post not found'}), 404
        
        del scheduled_posts[post_id]
        
        return jsonify({
            'message': 'Post deleted successfully',
            'post_id': post_id
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/facebook/connect', methods=['POST'])
def connect_facebook():
    """Facebook Page Connection API"""
    try:
        data = request.get_json()
        page_name = data.get('page_name', 'Test Business Page')
        access_token = data.get('access_token', 'mock_token_12345')
        
        # Store Facebook page info
        page_id = f"fb_page_{int(time.time())}"
        facebook_pages[page_id] = {
            'page_name': page_name,
            'access_token': access_token,
            'connected_at': datetime.now().isoformat()
        }
        
        return jsonify({
            'page_id': page_id,
            'page_name': page_name,
            'status': 'connected',
            'message': 'Facebook page connected successfully'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/facebook/publish/<post_id>', methods=['POST'])
def publish_to_facebook(post_id):
    """Publish post to Facebook"""
    try:
        if post_id not in scheduled_posts:
            return jsonify({'error': 'Post not found'}), 404
        
        post = scheduled_posts[post_id]
        
        # Simulate Facebook API call
        facebook_post_id = f"fb_post_{int(time.time())}"
        post.published = True
        post.facebook_post_id = facebook_post_id
        
        # Generate Facebook post URL
        facebook_url = f"https://www.facebook.com/posts/{facebook_post_id}"
        
        return jsonify({
            'post_id': post_id,
            'facebook_post_id': facebook_post_id,
            'facebook_url': facebook_url,
            'status': 'published',
            'message': 'Post published to Facebook successfully'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'businesses_count': len(business_profiles),
        'scheduled_posts_count': len(scheduled_posts),
        'facebook_pages_count': len(facebook_pages)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 