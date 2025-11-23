# 🚀 Starting the Medical Logistics Platform

## Quick Start

### Option 1: Using the startup script (Recommended)
```bash
cd /home/plop/Prj/mlgsti
./start_server.sh
```

### Option 2: Manual start
```bash
cd /home/plop/Prj/mlgsti
source venv/bin/activate
python3 start.py
```

## Access the Platform

Once the server is running, open your browser and navigate to:

- **Dashboard**: http://localhost:5000
- **Equipment**: http://localhost:5000/equipment
- **Locations**: http://localhost:5000/locations
- **Maintenance**: http://localhost:5000/maintenance
- **Search**: http://localhost:5000/search

## Server Status

The server will show:
- ✅ Database initialization
- ✅ Mock data generation (if database is empty)
- ✅ Server running on http://localhost:5000

## Stopping the Server

Press `Ctrl+C` in the terminal to stop the server.

## Troubleshooting

If you see "Port 5000 already in use":
```bash
lsof -ti:5000 | xargs kill -9
```

If dependencies are missing:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

---

**The platform is ready to use!** 🏥

