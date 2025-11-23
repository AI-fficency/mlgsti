# 🗺️ Mock Data & Maps Guide

## ✅ Mock Data Generated

### Vehicles with GPS Coordinates
- **15 vehicles** generated with GPS coordinates
- Distributed around Paris area (48.8566, 2.3522)
- Each vehicle has:
  - GPS coordinates (latitude, longitude)
  - Address information
  - Status (available, in_use, maintenance)
  - Driver assignment
  - Tracking history (5 checkpoints per vehicle)

### Vehicle Types
- **Ambulance** - Red markers on map
- **Medical Van** - Blue markers on map
- **Delivery Truck** - Green markers on map
- **Mobile Clinic** - Green markers on map

## 🗺️ Map Features

### Vehicle Map View
**URL**: http://localhost:5000/vehicles/map-view

**Features**:
- Interactive map using Leaflet.js
- Color-coded markers by vehicle type:
  - 🔴 **Red**: Ambulances
  - 🔵 **Blue**: Medical Vehicles
  - 🟢 **Green**: Other vehicles
- Click markers for vehicle details
- Animated markers for vehicles "in_use"
- Focus button to center map on specific vehicle
- Real-time location display

### Fleet Insights Heat Map
**URL**: http://localhost:5000/vehicles/fleet-insights

**Features**:
- Heat map showing vehicle concentration
- Color gradient (blue → yellow → red)
- Individual vehicle markers
- Status-based marker colors:
  - 🟢 Green: Available
  - 🟠 Orange: In Use
  - 🔴 Red: Maintenance

## 📍 GPS Coordinates

All vehicles are distributed around Paris:
- **Base coordinates**: 48.8566°N, 2.3522°E
- **Distribution radius**: 5-15km
- **Realistic addresses**: Paris street names

## 🔧 Generate More Mock Data

### Quick Vehicle Generation
```bash
cd /home/plop/Prj/mlgsti
source venv/bin/activate
python3 generate_vehicles.py
```

### Full Mock Data (includes equipment, locations, etc.)
```bash
cd /home/plop/Prj/mlgsti
source venv/bin/activate
python3 -c "from mock_data import generate_mock_data; generate_mock_data()"
```

## 🎯 Map Markers

### Marker Colors
- **Red**: Ambulances (emergency vehicles)
- **Blue**: Medical vans (standard medical transport)
- **Green**: Delivery trucks and mobile clinics

### Marker Features
- **Click**: View vehicle details popup
- **Hover**: See vehicle information
- **Animation**: Pulsing effect for vehicles in use
- **Focus**: Button to center map on vehicle

## 📊 API Endpoints

### Vehicle Locations
```
GET /api/vehicles/locations
```
Returns JSON array of vehicles with GPS coordinates:
```json
[
  {
    "id": 1,
    "vehicle_id": "VH-1000",
    "name": "Ambulance 1",
    "type": "Ambulance",
    "status": "available",
    "lat": 48.8566,
    "lng": 2.3522,
    "address": "Avenue de la République 123, Paris"
  }
]
```

## 🚀 View Maps

1. **Vehicle Map**: http://localhost:5000/vehicles/map-view
   - Shows all vehicles on interactive map
   - Click markers for details
   - Focus on specific vehicles

2. **Fleet Insights**: http://localhost:5000/vehicles/fleet-insights
   - Heat map visualization
   - Fleet statistics
   - Vehicle distribution analysis

## ✨ Features

- ✅ 15 vehicles with GPS coordinates
- ✅ Interactive maps with markers
- ✅ Color-coded by vehicle type
- ✅ Real-time location tracking
- ✅ Click markers for details
- ✅ Heat map visualization
- ✅ Focus on specific vehicles
- ✅ Status-based animations

---

**All mock data is generated and maps are ready to use!** 🎉

