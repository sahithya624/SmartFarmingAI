"""
Simple test script to verify SmartFarmingAI structure
Run this before installing dependencies to check file structure
"""
import os
from pathlib import Path

def check_structure():
    """Check if all required files and directories exist"""
    
    base_dir = Path(__file__).parent
    
    required_structure = {
        "files": [
            "README.md",
            "requirements.txt",
            ".env.example",
            ".gitignore",
            "backend/main.py",
            "backend/config.py",
            "backend/__init__.py",
        ],
        "directories": [
            "backend/api/routes",
            "backend/services",
            "backend/ml_models",
            "backend/data_processing",
            "backend/iot",
            "backend/utils",
            "ml_notebooks",
            "frontend",
        ]
    }
    
    print("🔍 Checking SmartFarmingAI Project Structure...\n")
    
    all_good = True
    
    # Check files
    print("📄 Checking Files:")
    for file_path in required_structure["files"]:
        full_path = base_dir / file_path
        if full_path.exists():
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} - MISSING")
            all_good = False
    
    print("\n📁 Checking Directories:")
    for dir_path in required_structure["directories"]:
        full_path = base_dir / dir_path
        if full_path.exists() and full_path.is_dir():
            print(f"  ✅ {dir_path}")
        else:
            print(f"  ❌ {dir_path} - MISSING")
            all_good = False
    
    print("\n" + "="*50)
    if all_good:
        print("✅ All required files and directories are present!")
        print("\n📦 Next Steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Copy .env.example to .env and configure")
        print("3. Start server: uvicorn backend.main:app --reload")
    else:
        print("❌ Some files or directories are missing!")
        print("Please check the structure and create missing items.")
    
    return all_good

if __name__ == "__main__":
    check_structure()
