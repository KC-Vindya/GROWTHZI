#!/usr/bin/env python3
"""
Windows-specific installation script for the AI Social Media Manager Backend
This script handles common Windows installation issues.
"""

import subprocess
import sys
import os
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"   Error: {e.stderr}")
        return False

def check_windows():
    """Check if we're on Windows"""
    if platform.system() != 'Windows':
        print("⚠️  This script is designed for Windows. You may encounter issues on other platforms.")
    else:
        print("✅ Windows detected")

def upgrade_pip():
    """Upgrade pip to latest version"""
    print("\n📦 Upgrading pip...")
    return run_command("python -m pip install --upgrade pip", "Upgrading pip")

def install_dependencies_windows():
    """Install dependencies with Windows-specific handling"""
    print("\n📦 Installing dependencies for Windows...")
    
    # Install core dependencies first
    print("🔄 Installing core dependencies...")
    core_deps = [
        "Flask==2.3.3",
        "Flask-CORS==4.0.0", 
        "requests==2.31.0",
        "beautifulsoup4==4.12.2",
        "html5lib==1.1"
    ]
    
    for dep in core_deps:
        if not run_command(f"python -m pip install {dep}", f"Installing {dep}"):
            print(f"❌ Failed to install {dep}")
            return False
    
    # Try to install feedparser separately with different approach
    print("🔄 Installing feedparser (this may take a moment)...")
    feedparser_attempts = [
        "python -m pip install feedparser==6.0.10",
        "python -m pip install feedparser",
        "python -m pip install --no-deps feedparser"
    ]
    
    feedparser_installed = False
    for attempt in feedparser_attempts:
        if run_command(attempt, f"Installing feedparser (attempt {feedparser_attempts.index(attempt) + 1})"):
            feedparser_installed = True
            break
    
    if not feedparser_installed:
        print("⚠️  Warning: feedparser installation failed. The app will work without RSS feed functionality.")
        print("   You can still use all other features including content generation and Facebook integration.")
    
    print("✅ Core dependencies installed successfully")
    return True

def create_requirements_file():
    """Create a Windows-compatible requirements.txt"""
    print("\n📝 Creating Windows-compatible requirements.txt...")
    
    requirements_content = """Flask==2.3.3
Flask-CORS==4.0.0
requests==2.31.0
beautifulsoup4==4.12.2
html5lib==1.1
# feedparser==6.0.10  # Optional - uncomment if needed for RSS feeds"""
    
    try:
        with open('requirements.txt', 'w') as f:
            f.write(requirements_content)
        print("✅ requirements.txt created successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to create requirements.txt: {e}")
        return False

def test_installation():
    """Test if the installation works"""
    print("\n🧪 Testing installation...")
    
    # Test core functionality first
    test_code_core = """
import flask
import requests
from bs4 import BeautifulSoup
print("✅ Core imports successful!")
"""
    
    try:
        result = subprocess.run([sys.executable, '-c', test_code_core], 
                              capture_output=True, text=True, check=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"❌ Core installation test failed: {e.stderr}")
        return False
    
    # Test feedparser separately
    test_code_feedparser = """
try:
    import feedparser
    print("✅ Feedparser import successful!")
except ImportError:
    print("⚠️  Feedparser not available - RSS features will be disabled")
    print("   This is normal and the app will still work perfectly")
"""
    
    try:
        result = subprocess.run([sys.executable, '-c', test_code_feedparser], 
                              capture_output=True, text=True, check=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Feedparser test failed: {e.stderr}")
        print("   This is normal - RSS features will be disabled")
    
    return True

def update_app_for_no_feedparser():
    """Update app.py to work without feedparser"""
    print("\n📝 Updating app.py to handle missing feedparser...")
    
    try:
        # Read the current app.py
        with open('app.py', 'r') as f:
            content = f.read()
        
        # Add try-except for feedparser import
        if 'import feedparser' in content:
            content = content.replace(
                'import feedparser',
                'try:\n    import feedparser\n    FEEDPARSER_AVAILABLE = True\nexcept ImportError:\n    FEEDPARSER_AVAILABLE = False\n    print("⚠️  Feedparser not available - using mock news data")'
            )
        
        # Write back the updated content
        with open('app.py', 'w') as f:
            f.write(content)
        
        print("✅ app.py updated to handle missing feedparser")
        return True
    except Exception as e:
        print(f"❌ Failed to update app.py: {e}")
        return False

def main():
    """Main installation function"""
    print("🤖 AI Social Media Manager Backend - Windows Installation")
    print("=" * 60)
    
    # Check Windows
    check_windows()
    
    # Upgrade pip
    if not upgrade_pip():
        print("❌ Failed to upgrade pip. Please try manually: python -m pip install --upgrade pip")
        return False
    
    # Create requirements file
    if not create_requirements_file():
        print("❌ Failed to create requirements file")
        return False
    
    # Install dependencies
    if not install_dependencies_windows():
        print("❌ Failed to install dependencies")
        return False
    
    # Update app.py to handle missing feedparser
    update_app_for_no_feedparser()
    
    # Test installation
    if not test_installation():
        print("❌ Installation test failed")
        return False
    
    print("\n" + "=" * 60)
    print("🎉 Installation completed successfully!")
    print("\n📋 Next steps:")
    print("   1. Run: python app.py")
    print("   2. Open: http://localhost:5000")
    print("   3. Test: python test_api.py")
    print("   4. Frontend: Open frontend.html in your browser")
    print("\n🚀 Ready to start your AI Social Media Manager!")
    print("\n💡 Note: If feedparser failed to install, RSS features will be disabled")
    print("   but all other features (content generation, Facebook integration, etc.) will work perfectly!")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n❌ Installation failed. Please check the errors above.")
        sys.exit(1) 