#!/usr/bin/env python3
"""
Test script for the integrated M1 Floor Plan Generator
"""

import requests
import time
import json
from pathlib import Path

def test_api_health():
    """Test if the API server is running"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API Health: {data}")
            return True
        else:
            print(f"❌ API Health failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ API Health error: {e}")
        return False

def test_web_interface():
    """Test if the web interface is accessible"""
    try:
        response = requests.get("http://localhost:3000", timeout=5)
        if response.status_code == 200:
            print("✅ Web interface is accessible")
            return True
        else:
            print(f"❌ Web interface failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Web interface error: {e}")
        return False

def test_generation():
    """Test floor plan generation"""
    try:
        # Test data
        test_data = {
            "prompt": "Modern 2-bedroom apartment with open concept kitchen",
            "style": "modern",
            "output_size": 256,  # Small for fast testing
            "num_inference_steps": 10,  # Fast for testing
            "features": ["open concept"]
        }
        
        print("🎨 Testing floor plan generation...")
        response = requests.post(
            "http://localhost:8000/api/generate",
            json=test_data,
            timeout=120  # 2 minutes timeout for generation
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Generation successful: {data['message']}")
            print(f"   Generation time: {data.get('generation_time', 'N/A')}s")
            print(f"   Image URL: {data.get('image_url', 'N/A')}")
            return True
        else:
            print(f"❌ Generation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Generation error: {e}")
        return False

def test_examples():
    """Test example prompts endpoint"""
    try:
        response = requests.get("http://localhost:8000/api/examples", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Examples loaded: {len(data.get('examples', []))} examples")
            return True
        else:
            print(f"❌ Examples failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Examples error: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("🧪 Testing M1 Floor Plan Generator Integration")
    print("="*60)
    
    # Wait a moment for servers to start
    print("⏳ Waiting for servers to start...")
    time.sleep(10)
    
    tests = [
        ("API Health Check", test_api_health),
        ("Web Interface", test_web_interface),
        ("Example Prompts", test_examples),
        ("Floor Plan Generation", test_generation),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n🔍 Running: {test_name}")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("📊 Test Results Summary")
    print("="*60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\n🎯 Overall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("🎉 All tests passed! The integration is working correctly.")
        print("\n🌐 You can now access the web interface at: http://localhost:3000")
        print("🔧 API documentation at: http://localhost:8000/docs")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        print("💡 Make sure both servers are running:")
        print("   python3 web_server.py")

if __name__ == "__main__":
    main()
