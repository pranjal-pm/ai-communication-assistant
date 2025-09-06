#!/usr/bin/env python3
"""
Startup script for the AI Communication Assistant frontend
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def check_node_version():
    """Check if Node.js version is compatible"""
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        version = result.stdout.strip()
        major_version = int(version[1:].split('.')[0])
        if major_version < 18:
            print(f"Error: Node.js 18 or higher is required (found {version})")
            sys.exit(1)
        print(f"✓ Node.js {version} detected")
        return True
    except FileNotFoundError:
        print("Error: Node.js is not installed")
        print("Please install Node.js 18 or higher from https://nodejs.org/")
        sys.exit(1)

def check_npm_packages():
    """Check if npm packages are installed"""
    package_json = Path("frontend/package.json")
    node_modules = Path("frontend/node_modules")
    
    if not package_json.exists():
        print("Error: package.json not found in frontend directory")
        sys.exit(1)
    
    if not node_modules.exists():
        print("Installing npm packages...")
        try:
            subprocess.run(["npm", "install"], cwd="frontend", check=True)
            print("✓ npm packages installed")
        except subprocess.CalledProcessError:
            print("Error: Failed to install npm packages")
            sys.exit(1)
    else:
        print("✓ npm packages are installed")

def setup_next_config():
    """Set up Next.js configuration"""
    next_config = Path("frontend/next.config.js")
    if not next_config.exists():
        print("Creating Next.js configuration...")
        config_content = '''/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
  },
}

module.exports = nextConfig'''
        
        with open(next_config, "w") as f:
            f.write(config_content)
        print("✓ Next.js configuration created")

def start_dev_server():
    """Start the Next.js development server"""
    print("Starting AI Communication Assistant frontend...")
    print("Application will be available at: http://localhost:3000")
    print("\nPress Ctrl+C to stop the server\n")
    
    try:
        subprocess.run(["npm", "run", "dev"], cwd="frontend")
    except KeyboardInterrupt:
        print("\nServer stopped.")

def main():
    """Main startup function"""
    print("AI Communication Assistant - Frontend Startup")
    print("=" * 50)
    
    # Check Node.js version
    check_node_version()
    
    # Check and install npm packages
    check_npm_packages()
    
    # Setup Next.js configuration
    setup_next_config()
    
    # Start development server
    start_dev_server()

if __name__ == "__main__":
    main()
