# 🏥 Medical Logistics Platform (MLGSTI)

A comprehensive Python-based medical logistics platform for tracking equipment, vehicles, locations, and maintenance in hospitals. Features real-time vehicle tracking, weather alerts, traffic information, and emergency dispatch capabilities.

## ✨ Features

### Core Functionality
- **Equipment Management**: Track medical equipment with QR code generation
- **Location Tracking**: Manage hospital locations with GPS coordinates
- **Vehicle Fleet**: Real-time tracking of ambulances and medical vehicles
- **Maintenance Scheduling**: Track equipment maintenance and schedules
- **QR Code Generation**: Generate QR codes for equipment identification

### Advanced Features
- **Interactive Maps**: Real-time vehicle location tracking with Leaflet.js
- **Heat Map Visualization**: Vehicle concentration analysis
- **Weather Alerts**: Flood, rain, wind, and heatwave alerts with adaptive responses
- **Traffic Information**: Real-time traffic incidents and news
- **Emergency Dispatch**: Multi-institution emergency notification system
- **Location Insights**: GPS-based risk assessment and analytics

### UI Features
- **Dark/Light Theme**: Toggle between themes
- **Multi-language Support**: English, French, and German translations
- **Responsive Design**: Works on desktop and mobile devices
- **Interactive Charts**: Data visualization with Chart.js

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/mlgsti.git
   cd mlgsti
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   Or use the install script:
   ```bash
   chmod +x install.sh
   ./install.sh
   ```

4. **Start the server**
   ```bash
   python3 start.py
   ```

   Or use the run script:
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

5. **Access the platform**
   - Open your browser: http://localhost:5000
   - Default port: 5000

### Generate Mock Data

```bash
# Generate vehicles with GPS coordinates
python3 generate_vehicles.py

# Generate full mock data (equipment, locations, etc.)
python3 -c "from mock_data import generate_mock_data; generate_mock_data()"
```

## 📁 Project Structure

```
mlgsti/
├── app.py                 # Main Flask application
├── database.py           # Database management
├── qr_generator.py       # QR code generation
├── weather_service.py    # Weather and traffic services
├── emergency_dispatch.py # Emergency dispatch system
├── translations.py       # Multi-language support
├── mock_data.py         # Mock data generator
├── generate_vehicles.py # Quick vehicle generator
├── start.py             # Server startup script
├── requirements.txt     # Python dependencies
├── templates/           # HTML templates
├── static/             # CSS, images, QR codes
└── README.md           # This file
```

## 🌐 Available Pages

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

## 🗺️ Map Features

### Vehicle Map
- Interactive map with Leaflet.js
- Color-coded markers by vehicle type
- Click markers for vehicle details
- Focus on specific vehicles
- Real-time location tracking

### Heat Map
- Vehicle concentration visualization
- Color gradient (blue → yellow → red)
- Status-based markers

## 🎨 Themes & Languages

### Themes
- **Light Theme**: Default light interface
- **Dark Theme**: Dark mode for low-light environments
- Toggle via moon/sun icon in navigation bar

### Languages
- **English (EN)**: Default
- **French (FR)**: Full translation
- **German (DE)**: Full translation
- Switch via language buttons in navigation bar

## 📊 API Endpoints

- `GET /api/stats` - Dashboard statistics
- `GET /api/vehicles` - All vehicles
- `GET /api/vehicles/locations` - Vehicle locations with GPS
- `GET /api/alerts` - Weather alerts
- `GET /api/traffic` - Traffic incidents

## 🔧 Configuration

### Database
- SQLite database: `medical_logistics.db`
- Automatically created on first run
- Schema initialized automatically

### Email (Emergency Dispatch)
Edit `emergency_dispatch.py` to configure SMTP:
```python
emergency_dispatch = EmergencyDispatch(
    smtp_server='smtp.gmail.com',
    smtp_port=587,
    email_user='your-email@gmail.com',
    email_password='your-password'
)
```

## 🛠️ Development

### Run in Development Mode
```bash
python3 start.py
```

### Stop Server
```bash
./stop_server.sh
```

### Check Server Status
```bash
lsof -ti:5000  # Check if port is in use
```

## 📝 Dependencies

- Flask 3.0.0
- qrcode[pil] 7.4.2
- Pillow 10.1.0
- requests

See `requirements.txt` for complete list.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 🐛 Troubleshooting

### Connection Refused
- Ensure server is running: `python3 start.py`
- Check port 5000 is available: `lsof -ti:5000`

### Database Issues
- Delete `medical_logistics.db` to reset
- Run mock data generator to populate

### QR Code Generation Errors
- Ensure Pillow is installed: `pip install Pillow`
- Check write permissions for `static/qr_codes/`

## 📞 Support

For issues and questions, please open an issue on GitHub.

## 🎯 Roadmap

- [ ] Real-time GPS tracking integration
- [ ] Mobile app companion
- [ ] Advanced analytics dashboard
- [ ] Integration with hospital systems
- [ ] Automated maintenance scheduling
- [ ] Multi-user authentication

---

**Built with ❤️ for better medical logistics management**
