#!/usr/bin/env python3
"""
M1 Floor Plan Generator - Startup Script
=======================================
Easy way to start the complete web application
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    try:
        import torch
        import diffusers
        import fastapi
        import uvicorn
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("📦 Installing dependencies...")
        
        try:
            subprocess.run([
                sys.executable, "-m", "pip", "install", "-r", "requirements_web.txt"
            ], check=True)
            print("✅ Dependencies installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies")
            return False

def check_files():
    """Check if all required files exist"""
    print("📁 Checking required files...")
    
    required_files = [
        "m1_floorplan_generator.py",
        "api_server.py", 
        "index.html",
        "web_server.py"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        return False
    
    print("✅ All required files found")
    return True

def main():
    """Main startup function"""
    print("="*60)
    print("🏠 M1 Floor Plan Generator - Web Application")
    print("="*60)
    
    # Check if we're in the right directory
    if not Path("m1_floorplan_generator.py").exists():
        print("❌ Please run this script from the project directory")
        print("   The directory should contain m1_floorplan_generator.py")
        return
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependency check failed. Please install requirements manually:")
        print("   pip install -r requirements_web.txt")
        return
    
    # Check files
    if not check_files():
        print("❌ File check failed. Please ensure all files are present.")
        return
    
    print("\n🚀 Starting the M1 Floor Plan Generator web application...")
    print("   This will start both the API server and web interface")
    print("   Press Ctrl+C to stop both servers")
    print("="*60)
    
    try:
        # Start the web server (which also starts the API server)
        subprocess.run([sys.executable, "web_server.py"])
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")

if __name__ == "__main__":
    main()
