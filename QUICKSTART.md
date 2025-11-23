# Quick Start Guide

## 🚀 Quick Start

### Option 1: Using the startup script (Recommended)
```bash
cd /home/plop/Prj/mlgsti
./run.sh
```

### Option 2: Using Python directly
```bash
cd /home/plop/Prj/mlgsti
python3 start.py
```

### Option 3: Manual start
```bash
cd /home/plop/Prj/mlgsti

# Install dependencies (first time only)
pip install -r requirements.txt

# Run the application
python3 app.py
```

## 📋 First Time Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python3 start.py
   ```

3. **Access the platform:**
   - Open your browser
   - Navigate to: `http://localhost:5000`

## 🎯 What Happens on First Run

- Database is automatically created
- Mock data is generated (if database is empty):
  - 10+ locations (ER, ICU, OR, Lab, etc.)
  - 50+ equipment items across all categories
  - Maintenance records
  - Movement history

## 🏥 Platform Features

### Dashboard
- Real-time statistics
- Visual charts
- Upcoming maintenance alerts
- Recent equipment movements

### Equipment Management
- Add/Edit/View equipment
- Automatic QR code generation
- Location assignment
- Status tracking

### Location Management
- Track hospital locations
- Department organization
- Equipment count per location

### Maintenance Tracking
- Schedule maintenance
- Track history
- Technician assignment
- Cost tracking

### Search
- Quick search across equipment and locations
- Filter by various criteria

## 🔧 Troubleshooting

### Port 5000 already in use
If you get an error about port 5000 being in use:
```bash
# Find what's using port 5000
lsof -i :5000

# Or use a different port by editing app.py
# Change: app.run(..., port=5000)
# To: app.run(..., port=5001)
```

### Dependencies not found
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Database issues
Delete the database file and restart:
```bash
rm medical_logistics.db
python3 start.py
```

## 📱 Access URLs

- **Dashboard**: http://localhost:5000
- **Equipment**: http://localhost:5000/equipment
- **Locations**: http://localhost:5000/locations
- **Maintenance**: http://localhost:5000/maintenance
- **Search**: http://localhost:5000/search

## 🎨 Features Overview

✅ Comprehensive equipment tracking
✅ QR code generation and printing
✅ Location management
✅ Maintenance scheduling
✅ Movement history
✅ Dashboard with key indicators
✅ Search functionality
✅ Beautiful, modern UI
✅ Responsive design

Enjoy using the Medical Logistics Platform! 🏥

