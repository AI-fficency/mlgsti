# 🚀 Quick Start Guide

## ✅ Server Status

**The server is now running!** 🎉

- **URL**: http://localhost:5000
- **Status**: ✅ Active
- **Port**: 5000

## 🌐 Access the Platform

Open your web browser and navigate to:
```
http://localhost:5000
```

## 🎨 New Features Available

### 1. Theme Toggle
- Click the **moon/sun icon** in the top navigation bar
- Switch between **Light** and **Dark** themes
- Theme preference is saved for your session

### 2. Language Selection
- Click **EN** or **DE** in the top navigation bar
- Switch between **English** and **German**
- All navigation and UI elements are translated
- Language preference is saved for your session

## 📊 Available Pages

- **Dashboard**: http://localhost:5000
- **Equipment**: http://localhost:5000/equipment
- **Locations**: http://localhost:5000/locations
- **Location Insights**: http://localhost:5000/location-insights
- **Vehicles**: http://localhost:5000/vehicles
- **Vehicle Map**: http://localhost:5000/vehicles/map-view
- **Fleet Insights**: http://localhost:5000/vehicles/fleet-insights
- **Maintenance**: http://localhost:5000/maintenance
- **Weather Alerts**: http://localhost:5000/alerts
- **Traffic**: http://localhost:5000/traffic
- **Emergency Dispatch**: http://localhost:5000/emergency-dispatch
- **Search**: http://localhost:5000/search

## 🔧 Server Management

### Check Server Status
```bash
cd /home/plop/Prj/mlgsti
ps -p $(cat server.pid)
```

### Stop Server
```bash
cd /home/plop/Prj/mlgsti
./stop_server.sh
```

### Restart Server
```bash
cd /home/plop/Prj/mlgsti
./stop_server.sh
source venv/bin/activate
python3 start.py
```

### View Server Logs
```bash
cd /home/plop/Prj/mlgsti
tail -f server.log
```

## 🐛 Troubleshooting

### If you see "Connection Refused"

1. **Check if server is running**:
   ```bash
   lsof -ti:5000
   ```

2. **If not running, start it**:
   ```bash
   cd /home/plop/Prj/mlgsti
   source venv/bin/activate
   python3 start.py
   ```

3. **Check for errors**:
   ```bash
   tail -50 server.log
   ```

### If port 5000 is already in use

```bash
# Find and kill the process
lsof -ti:5000 | xargs kill -9

# Or use a different port (edit app.py)
# Change: app.run(..., port=5000)
# To: app.run(..., port=5001)
```

## ✨ Features Summary

- ✅ Medical equipment tracking
- ✅ QR code generation
- ✅ Location management
- ✅ Vehicle fleet tracking
- ✅ Weather alerts
- ✅ Traffic information
- ✅ Emergency dispatch
- ✅ **Dark/Light theme toggle**
- ✅ **English/German translation**

---

**Everything is ready to use!** Open http://localhost:5000 in your browser. 🎉

