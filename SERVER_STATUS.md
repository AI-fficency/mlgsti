# 🚀 Server Status - Medical Logistics Platform

## ✅ Server is Running!

**Status**: ✅ **ACTIVE**
**Port**: 5000
**URL**: http://localhost:5000

## 📊 Access Points

- **Main Dashboard**: http://localhost:5000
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

### Start Server
```bash
cd /home/plop/Prj/mlgsti
source venv/bin/activate
python3 start.py
```

Or use the startup script:
```bash
./start_server.sh
```

### Stop Server
```bash
./stop_server.sh
```

Or manually:
```bash
# Find and kill process
lsof -ti:5000 | xargs kill -9
```

### Check Server Status
```bash
# Check if port is in use
lsof -ti:5000

# Check server process
ps aux | grep "python.*start.py"

# Test server response
curl http://localhost:5000
```

## 🐛 Troubleshooting

### Connection Refused Error

If you see "ERR_CONNECTION_REFUSED":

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

3. **Check for errors in server.log**:
   ```bash
   tail -50 server.log
   ```

4. **Check if port is blocked**:
   ```bash
   netstat -tlnp | grep 5000
   ```

### Port Already in Use

If port 5000 is already in use:

```bash
# Find what's using it
lsof -ti:5000

# Kill it
lsof -ti:5000 | xargs kill -9

# Or use a different port (edit app.py)
# Change: app.run(..., port=5000)
# To: app.run(..., port=5001)
```

### Server Crashes

1. Check server.log for errors
2. Verify all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```
3. Check database is accessible:
   ```bash
   python3 -c "from database import MedicalLogisticsDB; db = MedicalLogisticsDB(); print('OK')"
   ```

## 📝 Current Status

- ✅ Server is running on port 5000
- ✅ All routes are configured
- ✅ Database is initialized
- ✅ Mock data generation available
- ✅ All features are accessible

## 🎯 Quick Test

Test if server is working:
```bash
curl http://localhost:5000
```

Should return HTML with status 200.

---

**The server is ready to use!** Open http://localhost:5000 in your browser. 🎉

