#!/usr/bin/env python3
"""
Setup script for Customer Churn Prediction System
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        sys.exit(1)
    print(f"Python {sys.version_info.major}.{sys.version_info.minor} detected")

def create_virtual_environment():
    """Create virtual environment if it doesn't exist"""
    venv_path = Path("venv")
    if not venv_path.exists():
        print("Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("Virtual environment created successfully")
    else:
        print("Virtual environment already exists")

def install_dependencies():
    """Install required packages"""
    print("Installing dependencies...")
    
    # Determine the correct pip path
    if os.name == 'nt':  # Windows
        pip_path = "venv\\Scripts\\pip"
    else:  # Unix/Linux/MacOS
        pip_path = "venv/bin/pip"
    
    try:
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
        print("Dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        sys.exit(1)

def setup_environment():
    """Set up environment variables"""
    env_file = Path(".env")
    env_example = Path("env.example")
    
    if not env_file.exists() and env_example.exists():
        print("Setting up environment variables...")
        shutil.copy(env_example, env_file)
        print("Environment file created. Please edit .env with your API keys")
    elif env_file.exists():
        print("Environment file already exists")
    else:
        print("Warning: No environment template found")

def check_model_files():
    """Check if required model files exist"""
    required_files = [
        "churn_model.joblib",
        "test_predictions.csv", 
        "feature_importance.csv"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print("Warning: The following files are missing:")
        for file in missing_files:
            print(f"  - {file}")
        print("Please ensure these files are present for the application to work properly")
    else:
        print("All required model files found")

def main():
    """Main setup function"""
    print("Setting up Customer Churn Prediction System...")
    print("=" * 50)
    
    check_python_version()
    create_virtual_environment()
    install_dependencies()
    setup_environment()
    check_model_files()
    
    print("=" * 50)
    print("Setup completed!")
    print("\nNext steps:")
    print("1. Activate virtual environment:")
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
    else:  # Unix/Linux/MacOS
        print("   source venv/bin/activate")
    print("2. Edit .env file with your API keys")
    print("3. Run the application: python app.py")
    print("4. Open http://localhost:8050 in your browser")

if __name__ == "__main__":
    main() 