#!/usr/bin/env python3
"""
Backend API Testing Suite for Smooth Landing Page
Tests all API endpoints with various scenarios including success and error cases.
"""

import requests
import json
import os
from datetime import datetime
import sys

# Get backend URL from frontend .env file
def get_backend_url():
    try:
        with open('/app/frontend/.env', 'r') as f:
            for line in f:
                if line.startswith('REACT_APP_BACKEND_URL='):
                    return line.split('=', 1)[1].strip()
    except FileNotFoundError:
        print("❌ Frontend .env file not found")
        return None
    return None

BACKEND_URL = get_backend_url()
if not BACKEND_URL:
    print("❌ Could not find REACT_APP_BACKEND_URL in frontend/.env")
    sys.exit(1)

API_BASE = f"{BACKEND_URL}/api"

print(f"🔗 Testing backend at: {API_BASE}")
print("=" * 80)

class APITester:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.results = []
    
    def test_endpoint(self, method, endpoint, data=None, expected_status=200, description=""):
        """Test an API endpoint and return the result"""
        url = f"{API_BASE}{endpoint}"
        
        try:
            if method.upper() == 'GET':
                response = requests.get(url, timeout=10)
            elif method.upper() == 'POST':
                response = requests.post(url, json=data, timeout=10)
            elif method.upper() == 'DELETE':
                response = requests.delete(url, timeout=10)
            elif method.upper() == 'PATCH':
                response = requests.patch(url, json=data, timeout=10)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            # Check status code
            status_match = response.status_code == expected_status
            
            # Try to parse JSON response
            try:
                json_data = response.json()
                valid_json = True
            except:
                json_data = None
                valid_json = False
            
            if status_match and valid_json:
                self.passed += 1
                status = "✅ PASS"
            else:
                self.failed += 1
                status = "❌ FAIL"
            
            result = {
                'endpoint': endpoint,
                'method': method,
                'description': description,
                'expected_status': expected_status,
                'actual_status': response.status_code,
                'status_match': status_match,
                'valid_json': valid_json,
                'response_data': json_data,
                'status': status
            }
            
            self.results.append(result)
            
            print(f"{status} {method} {endpoint}")
            if description:
                print(f"    📝 {description}")
            print(f"    📊 Status: {response.status_code} (expected {expected_status})")
            if not status_match or not valid_json:
                print(f"    ⚠️  Response: {response.text[:200]}...")
            print()
            
            return result
            
        except requests.exceptions.RequestException as e:
            self.failed += 1
            result = {
                'endpoint': endpoint,
                'method': method,
                'description': description,
                'error': str(e),
                'status': "❌ FAIL"
            }
            self.results.append(result)
            print(f"❌ FAIL {method} {endpoint}")
            print(f"    📝 {description}")
            print(f"    ⚠️  Error: {str(e)}")
            print()
            return result

def main():
    tester = APITester()
    
    print("🚀 Starting Backend API Tests")
    print("=" * 80)
    
    # 1. Health Check Tests
    print("🏥 HEALTH CHECK TESTS")
    print("-" * 40)
    tester.test_endpoint('GET', '/', description="Root endpoint health check")
    tester.test_endpoint('GET', '/health', description="Health check endpoint")
    print()
    
    # 2. Newsletter API Tests
    print("📧 NEWSLETTER API TESTS")
    print("-" * 40)
    
    # Valid email subscription
    tester.test_endpoint(
        'POST', '/newsletter/subscribe',
        data={'email': 'sarah.johnson@techcorp.com'},
        description="Subscribe with valid email"
    )
    
    # Duplicate email subscription
    tester.test_endpoint(
        'POST', '/newsletter/subscribe',
        data={'email': 'sarah.johnson@techcorp.com'},
        description="Subscribe with duplicate email (should handle gracefully)"
    )
    
    # Invalid email subscription
    tester.test_endpoint(
        'POST', '/newsletter/subscribe',
        data={'email': 'invalid-email'},
        expected_status=422,
        description="Subscribe with invalid email format"
    )
    
    # Get subscriber count
    tester.test_endpoint(
        'GET', '/newsletter/subscribers/count',
        description="Get newsletter subscriber count"
    )
    print()
    
    # 3. Contact API Tests
    print("📞 CONTACT API TESTS")
    print("-" * 40)
    
    # Valid contact form submission
    contact_data = {
        'name': 'Marcus Chen',
        'email': 'marcus.chen@digitalinnovations.com',
        'subject': 'Partnership Inquiry for Digital Marketing Solutions',
        'message': 'Hello, I am interested in exploring partnership opportunities with Smooth. Our company specializes in digital marketing solutions and we believe there could be great synergy between our services. Could we schedule a call to discuss potential collaboration?'
    }
    tester.test_endpoint(
        'POST', '/contact/',
        data=contact_data,
        description="Submit valid contact form"
    )
    
    # Contact form with missing required fields
    invalid_contact = {
        'name': 'John',
        'email': 'john@example.com'
        # Missing subject and message
    }
    tester.test_endpoint(
        'POST', '/contact/',
        data=invalid_contact,
        expected_status=422,
        description="Submit contact form with missing fields"
    )
    
    # Get contact messages
    tester.test_endpoint(
        'GET', '/contact/messages',
        description="Get contact messages (admin endpoint)"
    )
    print()
    
    # 4. Blog API Tests
    print("📝 BLOG API TESTS")
    print("-" * 40)
    
    # Get all blog posts
    tester.test_endpoint(
        'GET', '/blog/posts',
        description="Get all blog posts"
    )
    
    # Get blog posts with pagination
    tester.test_endpoint(
        'GET', '/blog/posts?page=1&limit=3',
        description="Get blog posts with pagination"
    )
    
    # Get blog posts by category
    tester.test_endpoint(
        'GET', '/blog/posts?category=Marketing',
        description="Get blog posts filtered by category"
    )
    
    # Get blog posts by tag
    tester.test_endpoint(
        'GET', '/blog/posts?tag=automation',
        description="Get blog posts filtered by tag"
    )
    
    # Get specific blog post by slug
    tester.test_endpoint(
        'GET', '/blog/posts/mastering-modern-marketing-automation',
        description="Get blog post by valid slug"
    )
    
    # Get blog post with invalid slug
    tester.test_endpoint(
        'GET', '/blog/posts/non-existent-post',
        expected_status=404,
        description="Get blog post with invalid slug"
    )
    
    # Get blog categories
    tester.test_endpoint(
        'GET', '/blog/categories',
        description="Get all blog categories"
    )
    
    # Get blog tags
    tester.test_endpoint(
        'GET', '/blog/tags',
        description="Get all blog tags"
    )
    print()
    
    # 5. Testimonials API Tests
    print("⭐ TESTIMONIALS API TESTS")
    print("-" * 40)
    
    # Get all testimonials
    tester.test_endpoint(
        'GET', '/testimonials/',
        description="Get all testimonials"
    )
    
    # Get featured testimonials only
    tester.test_endpoint(
        'GET', '/testimonials/?featured_only=true',
        description="Get featured testimonials only"
    )
    
    # Get limited testimonials
    tester.test_endpoint(
        'GET', '/testimonials/?limit=3',
        description="Get limited number of testimonials"
    )
    
    # Get testimonial stats
    tester.test_endpoint(
        'GET', '/testimonials/stats',
        description="Get testimonial statistics"
    )
    print()
    
    # 6. Clients API Tests
    print("🏢 CLIENTS API TESTS")
    print("-" * 40)
    
    # Get all clients
    tester.test_endpoint(
        'GET', '/clients/',
        description="Get all client logos"
    )
    
    # Get active clients only
    tester.test_endpoint(
        'GET', '/clients/?active_only=true',
        description="Get active clients only"
    )
    print()
    
    # 7. Stats API Tests
    print("📊 STATS API TESTS")
    print("-" * 40)
    
    # Get site statistics
    tester.test_endpoint(
        'GET', '/stats/',
        description="Get site statistics for hero section"
    )
    
    # Get dashboard statistics
    tester.test_endpoint(
        'GET', '/stats/dashboard',
        description="Get comprehensive dashboard statistics"
    )
    print()
    
    # 8. Error Handling Tests
    print("🚨 ERROR HANDLING TESTS")
    print("-" * 40)
    
    # Test non-existent endpoint
    tester.test_endpoint(
        'GET', '/non-existent-endpoint',
        expected_status=404,
        description="Test non-existent endpoint"
    )
    print()
    
    # Print Summary
    print("=" * 80)
    print("📋 TEST SUMMARY")
    print("=" * 80)
    print(f"✅ Passed: {tester.passed}")
    print(f"❌ Failed: {tester.failed}")
    print(f"📊 Total: {tester.passed + tester.failed}")
    print(f"📈 Success Rate: {(tester.passed / (tester.passed + tester.failed) * 100):.1f}%")
    print()
    
    # Print failed tests details
    if tester.failed > 0:
        print("❌ FAILED TESTS DETAILS:")
        print("-" * 40)
        for result in tester.results:
            if result['status'] == "❌ FAIL":
                print(f"• {result['method']} {result['endpoint']}")
                if 'error' in result:
                    print(f"  Error: {result['error']}")
                elif 'actual_status' in result:
                    print(f"  Expected: {result['expected_status']}, Got: {result['actual_status']}")
                print()
    
    # Return exit code based on results
    return 0 if tester.failed == 0 else 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)