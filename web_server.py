"""
M1 Floor Plan Generator - Web Server
===================================
Simple web server to serve the frontend and integrate with the API
"""

import os
import subprocess
import time
import webbrowser
from pathlib import Path
import threading
import signal
import sys

def start_api_server():
    """Start the API server in a separate process"""
    print("🚀 Starting API server...")
    try:
        # Start the API server
        api_process = subprocess.Popen([
            sys.executable, "api_server.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait a moment for the server to start
        time.sleep(3)
        
        return api_process
    except Exception as e:
        print(f"❌ Failed to start API server: {e}")
        return None

def start_web_server():
    """Start a simple HTTP server for the frontend"""
    print("🌐 Starting web server...")
    try:
        # Start a simple HTTP server
        web_process = subprocess.Popen([
            sys.executable, "-m", "http.server", "3000"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        return web_process
    except Exception as e:
        print(f"❌ Failed to start web server: {e}")
        return None

def open_browser():
    """Open the web browser to the application"""
    time.sleep(2)  # Wait for servers to start
    print("🌐 Opening web browser...")
    webbrowser.open("http://localhost:3000")

def cleanup_processes(api_process, web_process):
    """Clean up processes on exit"""
    print("\n🛑 Shutting down servers...")
    
    if api_process:
        api_process.terminate()
        try:
            api_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            api_process.kill()
    
    if web_process:
        web_process.terminate()
        try:
            web_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            web_process.kill()
    
    print("✅ Servers stopped")

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    print("\n🛑 Received interrupt signal...")
    sys.exit(0)

def main():
    """Main function to start both servers"""
    print("="*60)
    print("🏠 M1 Floor Plan Generator - Web Interface")
    print("="*60)
    
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    
    # Check if required files exist
    if not Path("api_server.py").exists():
        print("❌ api_server.py not found!")
        return
    
    if not Path("index.html").exists():
        print("❌ index.html not found!")
        return
    
    if not Path("m1_floorplan_generator.py").exists():
        print("❌ m1_floorplan_generator.py not found!")
        return
    
    # Start API server
    api_process = start_api_server()
    if not api_process:
        print("❌ Failed to start API server. Exiting.")
        return
    
    # Start web server
    web_process = start_web_server()
    if not web_process:
        print("❌ Failed to start web server. Exiting.")
        cleanup_processes(api_process, None)
        return
    
    # Open browser in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    print("\n" + "="*60)
    print("✅ Both servers are running!")
    print("🌐 Frontend: http://localhost:3000")
    print("🔧 API: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop both servers")
    print("="*60)
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if api_process.poll() is not None:
                print("❌ API server stopped unexpectedly")
                break
            
            if web_process.poll() is not None:
                print("❌ Web server stopped unexpectedly")
                break
                
    except KeyboardInterrupt:
        pass
    finally:
        cleanup_processes(api_process, web_process)

if __name__ == "__main__":
    main()
