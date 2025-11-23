#!/usr/bin/env python3
"""
Quick test script to verify the platform setup
"""
import os
import sys

def test_setup():
    """Test if the platform is set up correctly"""
    print("Testing Medical Logistics Platform Setup...")
    print("=" * 60)
    
    errors = []
    warnings = []
    
    # Check Python version
    print("1. Checking Python version...", end=" ")
    if sys.version_info < (3, 8):
        errors.append("Python 3.8+ required")
        print("❌")
    else:
        print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}")
    
    # Check required files
    print("2. Checking required files...", end=" ")
    required_files = [
        'app.py',
        'database.py',
        'qr_generator.py',
        'requirements.txt',
        'mock_data.py'
    ]
    missing_files = [f for f in required_files if not os.path.exists(f)]
    if missing_files:
        errors.append(f"Missing files: {', '.join(missing_files)}")
        print("❌")
    else:
        print("✅ All required files present")
    
    # Check directories
    print("3. Checking directories...", end=" ")
    required_dirs = ['templates', 'static']
    missing_dirs = [d for d in required_dirs if not os.path.exists(d)]
    if missing_dirs:
        warnings.append(f"Missing directories: {', '.join(missing_dirs)}")
        print("⚠️")
    else:
        print("✅ Directories exist")
    
    # Check dependencies
    print("4. Checking dependencies...", end=" ")
    try:
        import flask
        import qrcode
        from PIL import Image
        print("✅ All dependencies installed")
    except ImportError as e:
        errors.append(f"Missing dependency: {e.name}")
        print("❌")
        print("   Run: pip install -r requirements.txt")
    
    # Check templates
    print("5. Checking templates...", end=" ")
    template_dir = 'templates'
    if os.path.exists(template_dir):
        templates = [f for f in os.listdir(template_dir) if f.endswith('.html')]
        if len(templates) >= 10:
            print(f"✅ {len(templates)} templates found")
        else:
            warnings.append(f"Only {len(templates)} templates found")
            print("⚠️")
    else:
        errors.append("Templates directory not found")
        print("❌")
    
    # Summary
    print("\n" + "=" * 60)
    if errors:
        print("❌ ERRORS FOUND:")
        for error in errors:
            print(f"   - {error}")
        print("\nPlease fix the errors before running the platform.")
        return False
    else:
        print("✅ Setup looks good!")
        if warnings:
            print("\n⚠️  WARNINGS:")
            for warning in warnings:
                print(f"   - {warning}")
        print("\nYou can now run the platform with:")
        print("   python3 start.py")
        print("   or")
        print("   ./run.sh")
        return True

if __name__ == '__main__':
    success = test_setup()
    sys.exit(0 if success else 1)

