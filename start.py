#!/usr/bin/env python3
"""
Main startup script for the AI Communication Assistant
"""

import os
import sys
import subprocess
import time
import threading
from pathlib import Path

def print_banner():
    """Print application banner"""
    print("=" * 60)
    print("🤖 AI-Powered Communication Assistant")
    print("=" * 60)
    print("A comprehensive email management system with AI capabilities")
    print("=" * 60)

def check_requirements():
    """Check if all requirements are met"""
    print("Checking requirements...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print("✅ Python version OK")
    
    # Check if backend directory exists
    if not Path("backend").exists():
        print("❌ Backend directory not found")
        return False
    print("✅ Backend directory found")
    
    # Check if frontend directory exists
    if not Path("frontend").exists():
        print("❌ Frontend directory not found")
        return False
    print("✅ Frontend directory found")
    
    return True

def setup_environment():
    """Set up environment file"""
    env_file = Path(".env")
    if not env_file.exists():
        print("Setting up environment file...")
        if Path("env.example").exists():
            with open("env.example", "r") as f:
                content = f.read()
            with open(".env", "w") as f:
                f.write(content)
            print("✅ .env file created from template")
            print("⚠️  Please configure your .env file with your credentials")
            return False
        else:
            print("❌ env.example file not found")
            return False
    print("✅ Environment file found")
    return True

def install_backend_dependencies():
    """Install backend dependencies"""
    print("Installing backend dependencies...")
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], check=True, capture_output=True)
        print("✅ Backend dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install backend dependencies: {e}")
        return False

def install_frontend_dependencies():
    """Install frontend dependencies"""
    print("Installing frontend dependencies...")
    try:
        subprocess.run([
            "npm", "install"
        ], cwd="frontend", check=True, capture_output=True)
        print("✅ Frontend dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install frontend dependencies: {e}")
        return False
    except FileNotFoundError:
        print("❌ Node.js not found. Please install Node.js 18+ from https://nodejs.org/")
        return False

def start_backend():
    """Start the backend server"""
    print("Starting backend server...")
    try:
        os.chdir("backend")
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ])
    except KeyboardInterrupt:
        print("\nBackend server stopped")
    except Exception as e:
        print(f"❌ Backend server error: {e}")

def start_frontend():
    """Start the frontend server"""
    print("Starting frontend server...")
    try:
        subprocess.run([
            "npm", "run", "dev"
        ], cwd="frontend")
    except KeyboardInterrupt:
        print("\nFrontend server stopped")
    except Exception as e:
        print(f"❌ Frontend server error: {e}")

def main():
    """Main function"""
    print_banner()
    
    # Check requirements
    if not check_requirements():
        print("\n❌ Requirements check failed. Please fix the issues above.")
        sys.exit(1)
    
    # Setup environment
    if not setup_environment():
        print("\n⚠️  Please configure your .env file and run this script again.")
        print("Required configuration:")
        print("- EMAIL_ADDRESS: Your Gmail address")
        print("- EMAIL_PASSWORD: Your Gmail app password")
        print("- OPENAI_API_KEY: Your OpenAI API key")
        sys.exit(1)
    
    # Install dependencies
    print("\nInstalling dependencies...")
    if not install_backend_dependencies():
        sys.exit(1)
    
    if not install_frontend_dependencies():
        sys.exit(1)
    
    print("\n🚀 Starting AI Communication Assistant...")
    print("Backend will be available at: http://localhost:8000")
    print("Frontend will be available at: http://localhost:3000")
    print("API documentation: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop both servers\n")
    
    try:
        # Start backend in a separate thread
        backend_thread = threading.Thread(target=start_backend, daemon=True)
        backend_thread.start()
        
        # Wait a moment for backend to start
        time.sleep(3)
        
        # Start frontend in main thread
        start_frontend()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down AI Communication Assistant...")
        print("Thank you for using AI Communication Assistant!")

if __name__ == "__main__":
    main()
