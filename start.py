#!/usr/bin/env python3
"""
Startup script for Medical Logistics Platform
Handles initialization and starts the Flask server
"""
import os
import sys

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['flask', 'qrcode', 'PIL']
    missing = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                __import__('PIL')
            else:
                __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print("❌ Missing required packages:", ', '.join(missing))
        print("Please install them with: pip install -r requirements.txt")
        return False
    return True

def setup_directories():
    """Create necessary directories"""
    directories = [
        'static',
        'static/qr_codes',
        'static/css',
        'templates'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    print("✅ Directories created")

def main():
    """Main startup function"""
    print("="*60)
    print("🏥 Medical Logistics Platform - Startup")
    print("="*60)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Setup directories
    setup_directories()
    
    # Import and run app
    try:
        from app import app, db
        
        # Check if database needs mock data
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM equipment")
        equipment_count = cursor.fetchone()['count']
        conn.close()
        
        if equipment_count == 0:
            print("\n📦 Database is empty. Generating mock data...")
            try:
                from mock_data import generate_mock_data
                generate_mock_data()
                print("✅ Mock data generated successfully!")
            except Exception as e:
                print(f"⚠️  Error generating mock data: {e}")
                print("Continuing with empty database...")
        
        print("\n" + "="*60)
        print("🚀 Server Starting...")
        print("="*60)
        print("📊 Dashboard: http://localhost:5000")
        print("🔧 Equipment: http://localhost:5000/equipment")
        print("📍 Locations: http://localhost:5000/locations")
        print("🔨 Maintenance: http://localhost:5000/maintenance")
        print("🔍 Search: http://localhost:5000/search")
        print("="*60)
        print("\nPress Ctrl+C to stop the server\n")
        
        app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
        
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()

