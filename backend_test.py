#!/usr/bin/env python3
"""
Backend Test Suite for Portfolio Contact Form
Tests the contact form backend integration including API endpoints and email functionality.
"""

import requests
import json
import time
import sys
from datetime import datetime

# Backend URL from frontend environment
BACKEND_URL = "https://admiring-jang-1.preview.emergentagent.com/api"

class ContactFormTester:
    def __init__(self):
        self.results = []
        self.passed = 0
        self.failed = 0
        
    def log_result(self, test_name, passed, message, details=None):
        """Log test result"""
        status = "✅ PASS" if passed else "❌ FAIL"
        result = {
            'test': test_name,
            'status': status,
            'message': message,
            'details': details,
            'timestamp': datetime.now().isoformat()
        }
        self.results.append(result)
        
        if passed:
            self.passed += 1
        else:
            self.failed += 1
            
        print(f"{status}: {test_name}")
        print(f"   {message}")
        if details:
            print(f"   Details: {details}")
        print()

    def test_backend_health(self):
        """Test if backend is running and accessible"""
        try:
            response = requests.get(f"{BACKEND_URL}/", timeout=10)
            if response.status_code == 200:
                self.log_result(
                    "Backend Health Check", 
                    True, 
                    "Backend is running and accessible",
                    f"Response: {response.json()}"
                )
                return True
            else:
                self.log_result(
                    "Backend Health Check", 
                    False, 
                    f"Backend returned status {response.status_code}",
                    f"Response: {response.text}"
                )
                return False
        except Exception as e:
            self.log_result(
                "Backend Health Check", 
                False, 
                "Failed to connect to backend",
                str(e)
            )
            return False

    def test_valid_contact_submission(self):
        """Test valid contact form submission"""
        test_data = {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "subject": "Portfolio Inquiry",
            "message": "Hello! I'm interested in your portfolio and would like to discuss potential collaboration opportunities."
        }
        
        try:
            response = requests.post(
                f"{BACKEND_URL}/contact",
                json=test_data,
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and data.get('id'):
                    self.log_result(
                        "Valid Contact Submission",
                        True,
                        "Contact form submitted successfully",
                        f"Response: {data}"
                    )
                    return data.get('id')
                else:
                    self.log_result(
                        "Valid Contact Submission",
                        False,
                        "Response missing success flag or ID",
                        f"Response: {data}"
                    )
                    return None
            else:
                self.log_result(
                    "Valid Contact Submission",
                    False,
                    f"Request failed with status {response.status_code}",
                    f"Response: {response.text}"
                )
                return None
                
        except Exception as e:
            self.log_result(
                "Valid Contact Submission",
                False,
                "Request failed with exception",
                str(e)
            )
            return None

    def test_invalid_email_format(self):
        """Test contact form with invalid email format"""
        test_data = {
            "name": "Jane Smith",
            "email": "invalid-email-format",
            "subject": "Test Subject",
            "message": "Test message with invalid email"
        }
        
        try:
            response = requests.post(
                f"{BACKEND_URL}/contact",
                json=test_data,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            # Should return 422 for validation error
            if response.status_code == 422:
                self.log_result(
                    "Invalid Email Format",
                    True,
                    "Correctly rejected invalid email format",
                    f"Status: {response.status_code}, Response: {response.text}"
                )
            else:
                self.log_result(
                    "Invalid Email Format",
                    False,
                    f"Expected 422 validation error, got {response.status_code}",
                    f"Response: {response.text}"
                )
                
        except Exception as e:
            self.log_result(
                "Invalid Email Format",
                False,
                "Request failed with exception",
                str(e)
            )

    def test_missing_required_fields(self):
        """Test contact form with missing required fields"""
        test_cases = [
            {"email": "test@example.com", "subject": "Test", "message": "Test"},  # Missing name
            {"name": "Test User", "subject": "Test", "message": "Test"},  # Missing email
            {"name": "Test User", "email": "test@example.com", "message": "Test"},  # Missing subject
            {"name": "Test User", "email": "test@example.com", "subject": "Test"},  # Missing message
        ]
        
        for i, test_data in enumerate(test_cases):
            missing_field = [field for field in ["name", "email", "subject", "message"] if field not in test_data][0]
            
            try:
                response = requests.post(
                    f"{BACKEND_URL}/contact",
                    json=test_data,
                    headers={"Content-Type": "application/json"},
                    timeout=10
                )
                
                # Should return 422 for validation error
                if response.status_code == 422:
                    self.log_result(
                        f"Missing Field: {missing_field}",
                        True,
                        f"Correctly rejected request missing {missing_field}",
                        f"Status: {response.status_code}"
                    )
                else:
                    self.log_result(
                        f"Missing Field: {missing_field}",
                        False,
                        f"Expected 422 validation error, got {response.status_code}",
                        f"Response: {response.text}"
                    )
                    
            except Exception as e:
                self.log_result(
                    f"Missing Field: {missing_field}",
                    False,
                    "Request failed with exception",
                    str(e)
                )

    def test_get_contact_requests(self):
        """Test GET /api/contact-requests endpoint"""
        try:
            response = requests.get(
                f"{BACKEND_URL}/contact-requests",
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success') and 'requests' in data:
                    self.log_result(
                        "Get Contact Requests",
                        True,
                        f"Successfully retrieved {len(data['requests'])} contact requests",
                        f"Response structure: {list(data.keys())}"
                    )
                else:
                    self.log_result(
                        "Get Contact Requests",
                        False,
                        "Response missing expected structure",
                        f"Response: {data}"
                    )
            else:
                self.log_result(
                    "Get Contact Requests",
                    False,
                    f"Request failed with status {response.status_code}",
                    f"Response: {response.text}"
                )
                
        except Exception as e:
            self.log_result(
                "Get Contact Requests",
                False,
                "Request failed with exception",
                str(e)
            )

    def run_all_tests(self):
        """Run all contact form tests"""
        print("=" * 60)
        print("PORTFOLIO CONTACT FORM BACKEND TESTING")
        print("=" * 60)
        print(f"Backend URL: {BACKEND_URL}")
        print(f"Test started at: {datetime.now().isoformat()}")
        print()
        
        # Test backend health first
        if not self.test_backend_health():
            print("❌ Backend is not accessible. Stopping tests.")
            return False
            
        # Run all contact form tests
        print("Running Contact Form API Tests...")
        print("-" * 40)
        
        # Test valid submission
        contact_id = self.test_valid_contact_submission()
        
        # Test validation errors
        self.test_invalid_email_format()
        self.test_missing_required_fields()
        
        # Test admin endpoint
        self.test_get_contact_requests()
        
        # Print summary
        print("=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {self.passed + self.failed}")
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")
        print(f"Success Rate: {(self.passed / (self.passed + self.failed) * 100):.1f}%")
        
        if self.failed > 0:
            print("\n❌ FAILED TESTS:")
            for result in self.results:
                if "❌ FAIL" in result['status']:
                    print(f"  - {result['test']}: {result['message']}")
        
        return self.failed == 0

if __name__ == "__main__":
    tester = ContactFormTester()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)