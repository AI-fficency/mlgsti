"""
Weather and Alert Service for Medical Logistics Platform
Provides weather alerts, traffic information, and adaptive responses
"""
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
import json

class WeatherAlertService:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        # Default coordinates (can be configured)
        self.default_lat = 48.8566  # Paris
        self.default_lng = 2.3522
        
    def get_weather_alerts(self, lat: float = None, lng: float = None) -> List[Dict]:
        """
        Get weather alerts for a location
        Returns mock data if no API key is provided
        """
        lat = lat or self.default_lat
        lng = lng or self.default_lng
        
        if not self.api_key:
            # Return mock weather alerts
            return self._get_mock_weather_alerts(lat, lng)
        
        # In production, integrate with OpenWeatherMap or similar API
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'lat': lat,
                'lon': lng,
                'appid': self.api_key,
                'units': 'metric'
            }
            response = requests.get(url, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                return self._parse_weather_data(data, lat, lng)
        except Exception as e:
            print(f"Weather API error: {e}")
        
        return self._get_mock_weather_alerts(lat, lng)
    
    def _get_mock_weather_alerts(self, lat: float, lng: float) -> List[Dict]:
        """Generate mock weather alerts for demonstration"""
        alerts = []
        current_hour = datetime.now().hour
        
        # Simulate different weather conditions based on time
        if current_hour >= 6 and current_hour < 12:
            # Morning - potential rain
            alerts.append({
                'type': 'rain',
                'severity': 'moderate',
                'description': 'Moderate rainfall expected in the area',
                'start_time': datetime.now(),
                'end_time': datetime.now() + timedelta(hours=3),
                'location_lat': lat,
                'location_lng': lng
            })
        
        if current_hour >= 14 and current_hour < 18:
            # Afternoon - potential heatwave
            alerts.append({
                'type': 'heatwave',
                'severity': 'high',
                'description': 'High temperature warning - heatwave conditions',
                'start_time': datetime.now(),
                'end_time': datetime.now() + timedelta(hours=6),
                'location_lat': lat,
                'location_lng': lng
            })
        
        # Random flood alert (10% chance)
        import random
        if random.random() < 0.1:
            alerts.append({
                'type': 'flood',
                'severity': 'high',
                'description': 'Flood warning - heavy rainfall may cause flooding',
                'start_time': datetime.now(),
                'end_time': datetime.now() + timedelta(hours=12),
                'location_lat': lat,
                'location_lng': lng
            })
        
        # Wind alert (20% chance)
        if random.random() < 0.2:
            alerts.append({
                'type': 'wind',
                'severity': 'moderate',
                'description': 'Strong winds expected - secure outdoor equipment',
                'start_time': datetime.now(),
                'end_time': datetime.now() + timedelta(hours=4),
                'location_lat': lat,
                'location_lng': lng
            })
        
        return alerts
    
    def _parse_weather_data(self, data: Dict, lat: float, lng: float) -> List[Dict]:
        """Parse weather API data into alerts"""
        alerts = []
        weather = data.get('weather', [{}])[0]
        main = data.get('main', {})
        wind = data.get('wind', {})
        
        # Check for extreme conditions
        temp = main.get('temp', 0)
        if temp > 35:
            alerts.append({
                'type': 'heatwave',
                'severity': 'high',
                'description': f'High temperature: {temp}°C',
                'start_time': datetime.now(),
                'end_time': datetime.now() + timedelta(hours=6),
                'location_lat': lat,
                'location_lng': lng
            })
        
        if wind.get('speed', 0) > 15:
            alerts.append({
                'type': 'wind',
                'severity': 'moderate',
                'description': f'Strong winds: {wind.get("speed")} m/s',
                'start_time': datetime.now(),
                'end_time': datetime.now() + timedelta(hours=4),
                'location_lat': lat,
                'location_lng': lng
            })
        
        weather_main = weather.get('main', '').lower()
        if 'rain' in weather_main or 'drizzle' in weather_main:
            alerts.append({
                'type': 'rain',
                'severity': 'moderate',
                'description': f'Rainfall: {weather.get("description", "")}',
                'start_time': datetime.now(),
                'end_time': datetime.now() + timedelta(hours=3),
                'location_lat': lat,
                'location_lng': lng
            })
        
        return alerts
    
    def get_adaptive_response(self, alert_type: str, severity: str, location_name: str = None) -> Dict:
        """Get adaptive response recommendations based on alert type"""
        responses = {
            'flood': {
                'high': {
                    'recommendation': 'Evacuate equipment from ground floor and basement areas. Move critical equipment to higher floors. Ensure backup power systems are operational.',
                    'priority': 'critical',
                    'actions': [
                        'Relocate ground floor equipment immediately',
                        'Activate emergency protocols',
                        'Notify all staff members',
                        'Check drainage systems',
                        'Prepare sandbags if available'
                    ]
                },
                'moderate': {
                    'recommendation': 'Monitor water levels. Prepare to relocate equipment if conditions worsen.',
                    'priority': 'high',
                    'actions': [
                        'Monitor weather conditions',
                        'Prepare relocation plans',
                        'Check equipment in vulnerable areas'
                    ]
                }
            },
            'rain': {
                'high': {
                    'recommendation': 'Heavy rainfall expected. Ensure all equipment is protected from water damage. Check for leaks in storage areas.',
                    'priority': 'high',
                    'actions': [
                        'Inspect roof and windows for leaks',
                        'Move equipment away from windows',
                        'Check drainage systems',
                        'Ensure backup systems are ready'
                    ]
                },
                'moderate': {
                    'recommendation': 'Moderate rainfall. Standard precautions recommended.',
                    'priority': 'medium',
                    'actions': [
                        'Check for potential water ingress points',
                        'Monitor equipment in exposed areas'
                    ]
                }
            },
            'wind': {
                'high': {
                    'recommendation': 'Strong winds expected. Secure all outdoor equipment and vehicles. Check building integrity.',
                    'priority': 'high',
                    'actions': [
                        'Secure outdoor equipment',
                        'Park vehicles in sheltered areas',
                        'Check windows and doors',
                        'Postpone non-essential vehicle movements'
                    ]
                },
                'moderate': {
                    'recommendation': 'Moderate winds. Secure loose items and monitor conditions.',
                    'priority': 'medium',
                    'actions': [
                        'Secure outdoor items',
                        'Monitor wind conditions'
                    ]
                }
            },
            'heatwave': {
                'high': {
                    'recommendation': 'Extreme heat warning. Ensure cooling systems are operational. Monitor temperature-sensitive equipment. Increase hydration for staff.',
                    'priority': 'high',
                    'actions': [
                        'Check HVAC systems',
                        'Monitor equipment temperatures',
                        'Ensure adequate cooling',
                        'Provide extra water for staff',
                        'Limit outdoor activities during peak heat'
                    ]
                },
                'moderate': {
                    'recommendation': 'High temperatures expected. Ensure proper ventilation and cooling.',
                    'priority': 'medium',
                    'actions': [
                        'Check ventilation systems',
                        'Monitor equipment temperatures'
                    ]
                }
            }
        }
        
        alert_responses = responses.get(alert_type, {}).get(severity, {
            'recommendation': 'Monitor conditions and take standard precautions.',
            'priority': 'medium',
            'actions': ['Monitor situation', 'Follow standard protocols']
        })
        
        return {
            'alert_type': alert_type,
            'severity': severity,
            'location_name': location_name,
            **alert_responses
        }

class TrafficService:
    def __init__(self):
        pass
    
    def get_traffic_incidents(self, lat: float = None, lng: float = None, radius: float = 5.0) -> List[Dict]:
        """
        Get traffic incidents near a location
        Returns mock data for demonstration
        """
        # In production, integrate with Google Maps API, TomTom API, or similar
        incidents = []
        
        # Mock traffic incidents
        import random
        if random.random() < 0.3:  # 30% chance of traffic incident
            incident_types = ['accident', 'road_closure', 'construction', 'congestion']
            severities = ['low', 'medium', 'high']
            
            incidents.append({
                'type': random.choice(incident_types),
                'severity': random.choice(severities),
                'location_lat': (lat or 48.8566) + (random.random() - 0.5) * 0.1,
                'location_lng': (lng or 2.3522) + (random.random() - 0.5) * 0.1,
                'description': f'{random.choice(incident_types).replace("_", " ").title()} reported in the area',
                'reported_at': datetime.now() - timedelta(minutes=random.randint(5, 60))
            })
        
        return incidents
    
    def get_traffic_news(self) -> List[Dict]:
        """Get traffic news and updates"""
        # Mock traffic news
        news_items = [
            {
                'title': 'Major highway construction affecting hospital access routes',
                'description': 'Construction on Highway A1 may cause delays. Alternative routes recommended.',
                'severity': 'medium',
                'timestamp': datetime.now() - timedelta(hours=2)
            },
            {
                'title': 'Rush hour traffic expected',
                'description': 'Heavy traffic expected during 5-7 PM. Plan routes accordingly.',
                'severity': 'low',
                'timestamp': datetime.now() - timedelta(hours=1)
            }
        ]
        
        return news_items

