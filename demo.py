#!/usr/bin/env python3
"""
Demo script for the M1 Floor Plan Generator
Shows how to use the integrated system programmatically
"""

import requests
import time
import json
from pathlib import Path

def demo_generation():
    """Demonstrate floor plan generation"""
    print("🏠 M1 Floor Plan Generator - Demo")
    print("="*50)
    
    # Example prompts to try
    examples = [
        {
            "name": "Modern Apartment",
            "prompt": "Modern 3-bedroom apartment with open concept kitchen and living room",
            "style": "modern",
            "features": ["open concept", "large windows"]
        },
        {
            "name": "Single Story House", 
            "prompt": "Single-story house blueprint with 2 bathrooms and master suite",
            "style": "traditional",
            "features": ["master suite", "walk-in closet"]
        },
        {
            "name": "Minimalist Loft",
            "prompt": "Minimalist loft with industrial design and large windows",
            "style": "minimalist", 
            "features": ["industrial style", "open spaces"]
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n🎨 Example {i}: {example['name']}")
        print(f"   Prompt: {example['prompt']}")
        print(f"   Style: {example['style']}")
        print(f"   Features: {', '.join(example['features'])}")
        
        # Prepare request data
        request_data = {
            "prompt": example['prompt'],
            "style": example['style'],
            "output_size": 256,  # Small for demo
            "num_inference_steps": 10,  # Fast for demo
            "features": example['features']
        }
        
        try:
            print("   ⏳ Generating...")
            start_time = time.time()
            
            response = requests.post(
                "http://localhost:8000/api/generate",
                json=request_data,
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                generation_time = time.time() - start_time
                
                print(f"   ✅ Generated in {generation_time:.2f}s")
                print(f"   📁 Saved as: {data.get('image_url', 'N/A')}")
                print(f"   🔗 Download: {data.get('download_url', 'N/A')}")
                
                # Save the image locally for demo
                if data.get('image_url'):
                    image_url = f"http://localhost:8000{data['image_url']}"
                    try:
                        img_response = requests.get(image_url)
                        if img_response.status_code == 200:
                            filename = f"demo_floorplan_{i}.png"
                            with open(filename, 'wb') as f:
                                f.write(img_response.content)
                            print(f"   💾 Downloaded: {filename}")
                    except Exception as e:
                        print(f"   ⚠️  Could not download image: {e}")
                
            else:
                print(f"   ❌ Generation failed: {response.status_code}")
                print(f"   Response: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Request failed: {e}")
        
        # Small delay between generations
        if i < len(examples):
            print("   ⏳ Waiting 2 seconds before next generation...")
            time.sleep(2)
    
    print(f"\n🎉 Demo completed! Generated {len(examples)} floor plans.")
    print("🌐 You can also use the web interface at: http://localhost:3000")

def check_servers():
    """Check if servers are running"""
    print("🔍 Checking if servers are running...")
    
    # Check API server
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ API server is running")
        else:
            print("❌ API server is not responding correctly")
            return False
    except requests.exceptions.RequestException:
        print("❌ API server is not running")
        print("💡 Start the servers with: python3 web_server.py")
        return False
    
    # Check web server
    try:
        response = requests.get("http://localhost:3000", timeout=5)
        if response.status_code == 200:
            print("✅ Web server is running")
        else:
            print("❌ Web server is not responding correctly")
            return False
    except requests.exceptions.RequestException:
        print("❌ Web server is not running")
        print("💡 Start the servers with: python3 web_server.py")
        return False
    
    return True

def main():
    """Main demo function"""
    print("🚀 M1 Floor Plan Generator - Demo Script")
    print("="*50)
    
    if not check_servers():
        print("\n❌ Servers are not running. Please start them first:")
        print("   python3 web_server.py")
        print("\n   Or use the one-command start:")
        print("   python3 start_app.py")
        return
    
    print("\n✅ Servers are running! Starting demo...")
    time.sleep(2)
    
    try:
        demo_generation()
    except KeyboardInterrupt:
        print("\n\n🛑 Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")

if __name__ == "__main__":
    main()
