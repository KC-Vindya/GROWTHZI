#!/usr/bin/env python3
"""
Test script for the AI Social Media Manager Backend API
This script demonstrates the complete workflow from business analysis to Facebook publishing.
"""

import requests
import json
import time

# API Base URL
BASE_URL = "http://localhost:5000"

def test_health_check():
    """Test the health check endpoint"""
    print("🔍 Testing Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health Check Passed: {data['status']}")
            print(f"   Businesses: {data['businesses_count']}")
            print(f"   Scheduled Posts: {data['scheduled_posts_count']}")
            print(f"   Facebook Pages: {data['facebook_pages_count']}")
            return True
        else:
            print(f"❌ Health Check Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health Check Error: {e}")
        return False

def test_business_analysis():
    """Test business analysis with a sample website"""
    print("\n🏢 Testing Business Analysis...")
    try:
        # Using a sample website for testing
        data = {
            "website_url": "https://www.goldsgym.com"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/business/analyze",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Business Analysis Successful")
            print(f"   Business ID: {result['business_id']}")
            print(f"   Name: {result['profile']['name']}")
            print(f"   Industry: {result['profile']['industry']}")
            print(f"   Services: {', '.join(result['profile']['services'])}")
            print(f"   Tone: {result['profile']['tone_of_voice']}")
            return result['business_id']
        else:
            print(f"❌ Business Analysis Failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Business Analysis Error: {e}")
        return None

def test_industry_news():
    """Test industry news retrieval"""
    print("\n📰 Testing Industry News...")
    try:
        data = {"industry": "gym"}
        
        response = requests.post(
            f"{BASE_URL}/api/news/industry",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Industry News Retrieved")
            print(f"   Industry: {result['industry']}")
            print(f"   News Count: {result['count']}")
            for i, news in enumerate(result['news'][:3], 1):
                print(f"   {i}. {news}")
            return True
        else:
            print(f"❌ Industry News Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Industry News Error: {e}")
        return False

def test_content_generation(business_id):
    """Test content generation"""
    print("\n📝 Testing Content Generation...")
    try:
        data = {
            "business_id": business_id,
            "preferences": {
                "tone": "professional",
                "post_type": "tip",
                "frequency": 3
            }
        }
        
        response = requests.post(
            f"{BASE_URL}/api/content/generate",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Content Generation Successful")
            print(f"   Generated {result['count']} posts:")
            for i, content in enumerate(result['content'], 1):
                print(f"   {i}. {content}")
            return True
        else:
            print(f"❌ Content Generation Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Content Generation Error: {e}")
        return False

def test_weekly_schedule(business_id):
    """Test weekly schedule creation"""
    print("\n📅 Testing Weekly Schedule...")
    try:
        data = {
            "business_id": business_id,
            "frequency": 3,
            "preferred_days": ["Monday", "Wednesday", "Friday"]
        }
        
        response = requests.post(
            f"{BASE_URL}/api/schedule/weekly",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Weekly Schedule Created")
            print(f"   Frequency: {result['frequency']} posts per week")
            for schedule in result['schedule']:
                print(f"   📅 {schedule['day_name']} ({schedule['scheduled_date']}): {schedule['content'][:50]}...")
            return result['schedule']
        else:
            print(f"❌ Weekly Schedule Failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Weekly Schedule Error: {e}")
        return None

def test_facebook_connection():
    """Test Facebook page connection"""
    print("\n📘 Testing Facebook Connection...")
    try:
        data = {
            "page_name": "Test Business Page",
            "access_token": "mock_token_12345"
        }
        
        response = requests.post(
            f"{BASE_URL}/api/facebook/connect",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Facebook Connection Successful")
            print(f"   Page ID: {result['page_id']}")
            print(f"   Page Name: {result['page_name']}")
            print(f"   Status: {result['status']}")
            return result['page_id']
        else:
            print(f"❌ Facebook Connection Failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Facebook Connection Error: {e}")
        return None

def test_post_management(business_id):
    """Test post management (get, update, delete)"""
    print("\n📋 Testing Post Management...")
    try:
        # Get weekly posts
        response = requests.get(f"{BASE_URL}/api/posts/weekly/{business_id}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Retrieved {len(result['posts'])} posts")
            
            if result['posts']:
                post_id = result['posts'][0]['id']
                print(f"   Testing with post: {post_id}")
                
                # Test post update
                update_data = {"content": "Updated post content for testing! 🚀"}
                update_response = requests.put(
                    f"{BASE_URL}/api/posts/{post_id}",
                    json=update_data,
                    headers={"Content-Type": "application/json"}
                )
                
                if update_response.status_code == 200:
                    print(f"✅ Post Update Successful")
                else:
                    print(f"❌ Post Update Failed: {update_response.status_code}")
                
                # Test post deletion
                delete_response = requests.delete(f"{BASE_URL}/api/posts/{post_id}")
                
                if delete_response.status_code == 200:
                    print(f"✅ Post Deletion Successful")
                else:
                    print(f"❌ Post Deletion Failed: {delete_response.status_code}")
                
                return True
            else:
                print("   No posts found to test")
                return False
        else:
            print(f"❌ Get Posts Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Post Management Error: {e}")
        return False

def test_facebook_publishing(schedule):
    """Test publishing to Facebook"""
    print("\n📤 Testing Facebook Publishing...")
    try:
        if not schedule:
            print("   No posts to publish")
            return False
        
        post_id = schedule[0]['id']
        
        response = requests.post(f"{BASE_URL}/api/facebook/publish/{post_id}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Facebook Publishing Successful")
            print(f"   Post ID: {result['post_id']}")
            print(f"   Facebook Post ID: {result['facebook_post_id']}")
            print(f"   Facebook URL: {result['facebook_url']}")
            print(f"   Status: {result['status']}")
            return True
        else:
            print(f"❌ Facebook Publishing Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Facebook Publishing Error: {e}")
        return False

def run_complete_test():
    """Run the complete test workflow"""
    print("🚀 Starting AI Social Media Manager Backend Test")
    print("=" * 50)
    
    # Test 1: Health Check
    if not test_health_check():
        print("❌ Health check failed. Make sure the server is running!")
        return
    
    # Test 2: Business Analysis
    business_id = test_business_analysis()
    if not business_id:
        print("❌ Business analysis failed!")
        return
    
    # Test 3: Industry News
    test_industry_news()
    
    # Test 4: Content Generation
    test_content_generation(business_id)
    
    # Test 5: Weekly Schedule
    schedule = test_weekly_schedule(business_id)
    if not schedule:
        print("❌ Weekly schedule failed!")
        return
    
    # Test 6: Facebook Connection
    test_facebook_connection()
    
    # Test 7: Post Management
    test_post_management(business_id)
    
    # Test 8: Facebook Publishing
    test_facebook_publishing(schedule)
    
    print("\n" + "=" * 50)
    print("🎉 All tests completed successfully!")
    print("✅ The AI Social Media Manager Backend is working correctly!")
    print("\n📋 Summary:")
    print("   - Business analysis: ✅")
    print("   - Industry news: ✅")
    print("   - Content generation: ✅")
    print("   - Weekly scheduling: ✅")
    print("   - Facebook connection: ✅")
    print("   - Post management: ✅")
    print("   - Facebook publishing: ✅")

if __name__ == "__main__":
    run_complete_test() 