"""
Medical Logistics Platform - Main Flask Application
A comprehensive platform for tracking medical equipment, locations, and maintenance
"""
from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for, flash, session
from datetime import datetime, timedelta
import os
import json
from database import MedicalLogisticsDB
from qr_generator import EquipmentQRGenerator
from weather_service import WeatherAlertService, TrafficService
from emergency_dispatch import EmergencyDispatch

# Custom Jinja filter for currency formatting
def currency_format(value):
    """Format number as currency"""
    if value is None:
        return '-'
    return f"${value:,.2f}"

app = Flask(__name__, static_folder='static', static_url_path='/static')
app.jinja_env.filters['currency'] = currency_format

# Import translations after app creation
from translations import translate, get_language, set_language, get_translations
app.jinja_env.filters['translate'] = translate
app.jinja_env.globals['get_language'] = get_language
app.jinja_env.globals['get_translations'] = get_translations

app.secret_key = 'medical_logistics_secret_key_2024'
app.config['UPLOAD_FOLDER'] = 'static/qr_codes'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Initialize database and QR generator
db = MedicalLogisticsDB()
qr_gen = EquipmentQRGenerator()
weather_service = WeatherAlertService()
traffic_service = TrafficService()
emergency_service = EmergencyDispatch()  # Renamed to avoid conflict with route function

# Ensure static directories exist
os.makedirs('static/qr_codes', exist_ok=True)
os.makedirs('templates', exist_ok=True)

@app.route('/')
def index():
    """Dashboard home page"""
    stats = db.get_dashboard_stats()
    upcoming_maintenance = db.get_upcoming_maintenance(30)
    recent_movements = db.get_movement_history()[:10]
    
    # Get active alerts and traffic
    active_alerts = db.get_active_weather_alerts()
    traffic_incidents = db.get_active_traffic_incidents()
    vehicles = db.get_all_vehicles()
    alert_responses = db.get_alert_responses()[:5]  # Top 5 pending responses
    
    return render_template('dashboard.html', 
                         stats=stats,
                         upcoming_maintenance=upcoming_maintenance,
                         recent_movements=recent_movements,
                         active_alerts=active_alerts,
                         traffic_incidents=traffic_incidents,
                         vehicles=vehicles,
                         alert_responses=alert_responses)

@app.route('/equipment')
def equipment_list():
    """List all equipment"""
    status_filter = request.args.get('status', None)
    equipment_list = db.get_all_equipment(status_filter)
    locations = db.get_all_locations()
    
    # Get location names for each equipment
    location_dict = {loc['id']: loc['name'] for loc in locations}
    for eq in equipment_list:
        if eq.get('current_location_id'):
            eq['location_name'] = location_dict.get(eq['current_location_id'], 'Unknown')
        else:
            eq['location_name'] = 'Not Assigned'
    
    return render_template('equipment_list.html', 
                         equipment=equipment_list,
                         locations=locations)

@app.route('/equipment/add', methods=['GET', 'POST'])
def add_equipment():
    """Add new equipment"""
    if request.method == 'POST':
        data = request.form.to_dict()
        
        # Generate QR code
        equipment_id = data.get('equipment_id')
        equipment_name = data.get('name')
        qr_path = qr_gen.generate_qr_code(
            equipment_id,
            equipment_name,
            {
                'category': data.get('category'),
                'serial': data.get('serial_number', '')
            }
        )
        data['qr_code_path'] = qr_path
        
        # Add to database
        db.add_equipment(data)
        flash('Equipment added successfully!', 'success')
        return redirect(url_for('equipment_list'))
    
    locations = db.get_all_locations()
    return render_template('equipment_form.html', 
                         equipment=None,
                         locations=locations,
                         form_action='add')

@app.route('/equipment/<int:equipment_id>')
def equipment_detail(equipment_id):
    """View equipment details"""
    equipment = db.get_equipment(equipment_id=equipment_id)
    if not equipment:
        flash('Equipment not found', 'error')
        return redirect(url_for('equipment_list'))
    
    # Get all locations for move form
    locations = db.get_all_locations()
    
    # Get location info
    if equipment.get('current_location_id'):
        location = next((l for l in locations if l['id'] == equipment['current_location_id']), None)
        equipment['location'] = location
    
    # Get maintenance history
    maintenance_history = db.get_maintenance_by_equipment(equipment_id)
    
    # Get movement history
    movement_history = db.get_movement_history(equipment_id)
    
    from datetime import datetime
    return render_template('equipment_detail.html',
                         equipment=equipment,
                         locations=locations,
                         maintenance_history=maintenance_history,
                         movement_history=movement_history,
                         current_date=datetime.now().date())

@app.route('/equipment/<int:equipment_id>/edit', methods=['GET', 'POST'])
def edit_equipment(equipment_id):
    """Edit equipment"""
    equipment = db.get_equipment(equipment_id=equipment_id)
    if not equipment:
        flash('Equipment not found', 'error')
        return redirect(url_for('equipment_list'))
    
    if request.method == 'POST':
        updates = request.form.to_dict()
        db.update_equipment(equipment_id, updates)
        flash('Equipment updated successfully!', 'success')
        return redirect(url_for('equipment_detail', equipment_id=equipment_id))
    
    locations = db.get_all_locations()
    return render_template('equipment_form.html',
                         equipment=equipment,
                         locations=locations,
                         form_action='edit')

@app.route('/equipment/<int:equipment_id>/qr')
def get_qr_code(equipment_id):
    """Get QR code image for equipment"""
    equipment = db.get_equipment(equipment_id=equipment_id)
    if not equipment:
        flash('Equipment not found', 'error')
        return redirect(url_for('equipment_list'))
    
    if not equipment.get('qr_code_path') or not os.path.exists(equipment['qr_code_path']):
        # Regenerate QR code if missing
        qr_path = qr_gen.generate_qr_code(
            equipment['equipment_id'],
            equipment['name'],
            {
                'category': equipment.get('category', ''),
                'serial': equipment.get('serial_number', '')
            }
        )
        db.update_equipment(equipment_id, {'qr_code_path': qr_path})
        equipment['qr_code_path'] = qr_path
    
    return send_file(equipment['qr_code_path'], mimetype='image/png')

@app.route('/equipment/<int:equipment_id>/regenerate-qr', methods=['POST'])
def regenerate_qr_code(equipment_id):
    """Regenerate QR code for equipment"""
    equipment = db.get_equipment(equipment_id=equipment_id)
    if not equipment:
        flash('Equipment not found', 'error')
        return redirect(url_for('equipment_list'))
    
    qr_path = qr_gen.generate_qr_code(
        equipment['equipment_id'],
        equipment['name'],
        {
            'category': equipment.get('category', ''),
            'serial': equipment.get('serial_number', '')
        }
    )
    
    db.update_equipment(equipment_id, {'qr_code_path': qr_path})
    flash('QR code regenerated successfully!', 'success')
    return redirect(url_for('equipment_detail', equipment_id=equipment_id))

@app.route('/equipment/<int:equipment_id>/move', methods=['POST'])
def move_equipment(equipment_id):
    """Move equipment to different location"""
    to_location_id = request.form.get('to_location_id')
    moved_by = request.form.get('moved_by', 'System')
    reason = request.form.get('reason', '')
    
    equipment = db.get_equipment(equipment_id=equipment_id)
    if not equipment:
        flash('Equipment not found', 'error')
        return redirect(url_for('equipment_list'))
    
    movement_data = {
        'equipment_id': equipment_id,
        'from_location_id': equipment.get('current_location_id'),
        'to_location_id': int(to_location_id),
        'moved_by': moved_by,
        'reason': reason
    }
    
    db.record_movement(movement_data)
    flash('Equipment moved successfully!', 'success')
    return redirect(url_for('equipment_detail', equipment_id=equipment_id))

@app.route('/locations')
def locations_list():
    """List all locations"""
    locations = db.get_all_locations()
    
    # Get equipment count for each location
    conn = db.get_connection()
    cursor = conn.cursor()
    for location in locations:
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM equipment 
            WHERE current_location_id = ? AND status = 'active'
        """, (location['id'],))
        location['equipment_count'] = cursor.fetchone()['count']
    conn.close()
    
    return render_template('locations_list.html', locations=locations)

@app.route('/locations/add', methods=['GET', 'POST'])
def add_location():
    """Add new location"""
    if request.method == 'POST':
        data = request.form.to_dict()
        db.add_location(data)
        flash('Location added successfully!', 'success')
        return redirect(url_for('locations_list'))
    
    return render_template('location_form.html', location=None, form_action='add')

@app.route('/locations/<int:location_id>')
def location_detail(location_id):
    """View location details"""
    locations = db.get_all_locations()
    location = next((l for l in locations if l['id'] == location_id), None)
    
    if not location:
        flash('Location not found', 'error')
        return redirect(url_for('locations_list'))
    
    # Get equipment at this location
    equipment_list = db.get_all_equipment('active')
    location_equipment = [eq for eq in equipment_list if eq.get('current_location_id') == location_id]
    
    return render_template('location_detail.html',
                         location=location,
                         equipment=location_equipment)

@app.route('/maintenance')
def maintenance_list():
    """List maintenance records"""
    from datetime import datetime
    equipment_id = request.args.get('equipment_id', type=int)
    
    if equipment_id:
        maintenance_list = db.get_maintenance_by_equipment(equipment_id)
    else:
        # Get all maintenance records
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT m.*, e.name as equipment_name, e.equipment_id as equipment_code
            FROM maintenance m
            JOIN equipment e ON m.equipment_id = e.id
            ORDER BY m.scheduled_date DESC
            LIMIT 100
        """)
        rows = cursor.fetchall()
        maintenance_list = [dict(row) for row in rows]
        conn.close()
    
    equipment_list = db.get_all_equipment('active')
    return render_template('maintenance_list.html',
                         maintenance=maintenance_list,
                         equipment_list=equipment_list,
                         current_date=datetime.now().date())

@app.route('/maintenance/add', methods=['GET', 'POST'])
def add_maintenance():
    """Add maintenance record"""
    if request.method == 'POST':
        data = request.form.to_dict()
        db.add_maintenance(data)
        flash('Maintenance record added successfully!', 'success')
        return redirect(url_for('maintenance_list'))
    
    equipment_list = db.get_all_equipment('active')
    return render_template('maintenance_form.html',
                         maintenance=None,
                         equipment_list=equipment_list,
                         form_action='add')

@app.route('/maintenance/<int:maintenance_id>/complete', methods=['POST'])
def complete_maintenance(maintenance_id):
    """Mark maintenance as completed"""
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE maintenance 
        SET status = 'completed', performed_date = ?
        WHERE id = ?
    """, (datetime.now().date().isoformat(), maintenance_id))
    conn.commit()
    conn.close()
    
    flash('Maintenance marked as completed!', 'success')
    return redirect(url_for('maintenance_list'))

@app.route('/api/stats')
def api_stats():
    """API endpoint for dashboard statistics"""
    stats = db.get_dashboard_stats()
    return jsonify(stats)

@app.route('/api/equipment')
def api_equipment():
    """API endpoint for equipment list"""
    status = request.args.get('status')
    equipment = db.get_all_equipment(status)
    return jsonify(equipment)

@app.route('/api/locations')
def api_locations():
    """API endpoint for locations"""
    locations = db.get_all_locations()
    return jsonify(locations)

@app.route('/api/maintenance/upcoming')
def api_upcoming_maintenance():
    """API endpoint for upcoming maintenance"""
    days = request.args.get('days', 30, type=int)
    maintenance = db.get_upcoming_maintenance(days)
    return jsonify(maintenance)

@app.route('/set-language/<lang>')
def set_language_route(lang):
    """Set language preference"""
    set_language(lang)
    return redirect(request.referrer or url_for('index'))

@app.route('/toggle-theme')
def toggle_theme():
    """Toggle between dark and light theme"""
    current_theme = session.get('theme', 'light')
    session['theme'] = 'dark' if current_theme == 'light' else 'light'
    return redirect(request.referrer or url_for('index'))

@app.route('/search')
def search():
    """Search equipment and locations"""
    query = request.args.get('q', '').strip()
    if not query:
        return render_template('search.html', results=None, query='')
    
    results = {
        'equipment': [],
        'locations': []
    }
    
    # Search equipment
    equipment_list = db.get_all_equipment()
    for eq in equipment_list:
        if (query.lower() in eq['name'].lower() or 
            query.lower() in eq.get('equipment_id', '').lower() or
            query.lower() in eq.get('serial_number', '').lower() or
            query.lower() in eq.get('category', '').lower()):
            results['equipment'].append(eq)
    
    # Search locations
    locations = db.get_all_locations()
    for loc in locations:
        if (query.lower() in loc['name'].lower() or
            query.lower() in loc.get('location_code', '').lower() or
            query.lower() in loc.get('department', '').lower()):
            results['locations'].append(loc)
    
    return render_template('search.html', results=results, query=query)

@app.route('/alerts')
def alerts_list():
    """List all weather alerts"""
    active_alerts = db.get_active_weather_alerts()
    all_responses = db.get_alert_responses()
    
    return render_template('alerts_list.html',
                         alerts=active_alerts,
                         responses=all_responses)

@app.route('/alerts/refresh', methods=['POST'])
def refresh_alerts():
    """Refresh weather alerts from service"""
    # Get locations with coordinates
    locations = db.get_all_locations()
    
    for location in locations:
        insights = db.get_location_insights(location['id'])
        if insights:
            lat, lng = insights.get('latitude'), insights.get('longitude')
            if lat and lng:
                alerts = weather_service.get_weather_alerts(lat, lng)
                for alert in alerts:
                    alert['location_name'] = location['name']
                    alert_id = db.add_weather_alert(alert)
                    
                    # Generate adaptive response
                    response = weather_service.get_adaptive_response(
                        alert['type'],
                        alert['severity'],
                        location['name']
                    )
                    db.add_alert_response({
                        'alert_id': alert_id,
                        'alert_type': alert['type'],
                        'response_type': 'recommendation',
                        'recommendation': response['recommendation'],
                        'priority': response['priority'],
                        'affected_locations': location['name']
                    })
    
    flash('Weather alerts refreshed successfully!', 'success')
    return redirect(url_for('alerts_list'))

@app.route('/vehicles')
def vehicles_list():
    """List all vehicles"""
    vehicles = db.get_all_vehicles()
    return render_template('vehicles_list.html', vehicles=vehicles)

@app.route('/vehicles/add', methods=['GET', 'POST'])
def add_vehicle():
    """Add new vehicle"""
    if request.method == 'POST':
        data = request.form.to_dict()
        db.add_vehicle(data)
        flash('Vehicle added successfully!', 'success')
        return redirect(url_for('vehicles_list'))
    
    return render_template('vehicle_form.html', vehicle=None, form_action='add')

@app.route('/vehicles/<int:vehicle_id>/update-location', methods=['POST'])
def update_vehicle_location(vehicle_id):
    """Update vehicle location"""
    lat = float(request.form.get('latitude'))
    lng = float(request.form.get('longitude'))
    address = request.form.get('address', '')
    
    db.update_vehicle_location(vehicle_id, lat, lng, address)
    flash('Vehicle location updated!', 'success')
    return redirect(url_for('vehicles_list'))

@app.route('/traffic')
def traffic_list():
    """List traffic incidents and news"""
    incidents = db.get_active_traffic_incidents()
    traffic_news = traffic_service.get_traffic_news()
    
    return render_template('traffic_list.html',
                         incidents=incidents,
                         traffic_news=traffic_news)

@app.route('/traffic/refresh', methods=['POST'])
def refresh_traffic():
    """Refresh traffic incidents"""
    locations = db.get_all_locations()
    
    for location in locations:
        insights = db.get_location_insights(location['id'])
        if insights:
            lat, lng = insights.get('latitude'), insights.get('longitude')
            if lat and lng:
                incidents = traffic_service.get_traffic_incidents(lat, lng)
                for incident in incidents:
                    incident['location_address'] = location['name']
                    db.add_traffic_incident(incident)
    
    flash('Traffic incidents refreshed!', 'success')
    return redirect(url_for('traffic_list'))

@app.route('/location-insights')
def location_insights_page():
    """Location insights dashboard"""
    locations = db.get_all_locations()
    location_data = []
    
    for location in locations:
        insights = db.get_location_insights(location['id'])
        location['insights'] = insights
        location_data.append(location)
    
    return render_template('location_insights.html', locations=location_data)

@app.route('/location-insights/<int:location_id>/update', methods=['POST'])
def update_location_insights(location_id):
    """Update location insights"""
    data = {
        'latitude': float(request.form.get('latitude', 0)),
        'longitude': float(request.form.get('longitude', 0)),
        'address': request.form.get('address', ''),
        'weather_risk_level': request.form.get('weather_risk_level', 'low'),
        'traffic_risk_level': request.form.get('traffic_risk_level', 'low'),
        'accessibility_score': int(request.form.get('accessibility_score', 100))
    }
    
    db.update_location_insights(location_id, data)
    flash('Location insights updated!', 'success')
    return redirect(url_for('location_insights_page'))

@app.route('/api/alerts')
def api_alerts():
    """API endpoint for alerts"""
    alerts = db.get_active_weather_alerts()
    return jsonify(alerts)

@app.route('/api/vehicles')
def api_vehicles():
    """API endpoint for vehicles"""
    vehicles = db.get_all_vehicles()
    return jsonify(vehicles)

@app.route('/api/traffic')
def api_traffic():
    """API endpoint for traffic"""
    incidents = db.get_active_traffic_incidents()
    return jsonify(incidents)

@app.route('/emergency-dispatch')
def emergency_dispatch():
    """Emergency dispatch interface"""
    contacts = emergency_service.get_emergency_contacts()
    return render_template('emergency_dispatch.html', contacts=contacts)

@app.route('/emergency-dispatch/send', methods=['POST'])
def send_emergency_dispatch():
    """Send emergency dispatch notification"""
    emergency_data = {
        'type': request.form.get('emergency_type'),
        'severity': request.form.get('severity'),
        'location': request.form.get('location'),
        'description': request.form.get('description'),
        'actions': request.form.get('actions', 'Please coordinate emergency response.')
    }
    
    # Get selected contacts
    selected_contacts = []
    contact_list = emergency_service.get_emergency_contacts()
    for contact in contact_list:
        if request.form.get(f"contact_{contact['institution'].replace(' ', '_')}"):
            selected_contacts.append(contact)
    
    if not selected_contacts:
        selected_contacts = contact_list  # Send to all if none selected
    
    # Send notifications
    result = emergency_service.send_emergency_notification(emergency_data, selected_contacts)
    
    flash(f"Emergency dispatch sent to {len(result['sent'])} contacts", 'success')
    return redirect(url_for('emergency_dispatch'))

@app.route('/vehicles/fleet-insights')
def fleet_insights():
    """Vehicle fleet insights and heat map"""
    vehicles = db.get_all_vehicles()
    
    # Calculate fleet statistics
    fleet_stats = {
        'total_vehicles': len(vehicles),
        'available': len([v for v in vehicles if v['status'] == 'available']),
        'in_use': len([v for v in vehicles if v['status'] == 'in_use']),
        'maintenance': len([v for v in vehicles if v['status'] == 'maintenance']),
        'by_type': {}
    }
    
    for vehicle in vehicles:
        vtype = vehicle['vehicle_type']
        fleet_stats['by_type'][vtype] = fleet_stats['by_type'].get(vtype, 0) + 1
    
    # Get vehicle locations for heat map
    vehicle_locations = []
    for vehicle in vehicles:
        if vehicle.get('current_location_lat') and vehicle.get('current_location_lng'):
            vehicle_locations.append({
                'id': vehicle['id'],
                'vehicle_id': vehicle['vehicle_id'],
                'name': vehicle['name'],
                'type': vehicle['vehicle_type'],
                'status': vehicle['status'],
                'lat': vehicle['current_location_lat'],
                'lng': vehicle['current_location_lng'],
                'address': vehicle.get('current_location_address', '')
            })
    
    return render_template('fleet_insights.html',
                         fleet_stats=fleet_stats,
                         vehicle_locations=vehicle_locations)

@app.route('/vehicles/map-view')
def vehicles_map():
    """Map view showing ambulance locations"""
    vehicles = db.get_all_vehicles()
    
    # Filter ambulances and medical vehicles
    ambulances = [v for v in vehicles if 'ambulance' in v['vehicle_type'].lower() or 
                  'medical' in v['vehicle_type'].lower() or 
                  'mobile' in v['vehicle_type'].lower()]
    
    # Get all vehicles with locations
    vehicle_locations = []
    for vehicle in vehicles:
        if vehicle.get('current_location_lat') and vehicle.get('current_location_lng'):
            vehicle_locations.append({
                'id': vehicle['id'],
                'vehicle_id': vehicle['vehicle_id'],
                'name': vehicle['name'],
                'type': vehicle['vehicle_type'],
                'status': vehicle['status'],
                'lat': vehicle['current_location_lat'],
                'lng': vehicle['current_location_lng'],
                'address': vehicle.get('current_location_address', ''),
                'driver': vehicle.get('driver_name', 'Not assigned')
            })
    
    return render_template('vehicles_map.html',
                         vehicles=vehicle_locations,
                         ambulances=ambulances)

@app.route('/api/vehicles/locations')
def api_vehicle_locations():
    """API endpoint for vehicle locations (for map)"""
    vehicles = db.get_all_vehicles()
    locations = []
    for vehicle in vehicles:
        if vehicle.get('current_location_lat') and vehicle.get('current_location_lng'):
            locations.append({
                'id': vehicle['id'],
                'vehicle_id': vehicle['vehicle_id'],
                'name': vehicle['name'],
                'type': vehicle['vehicle_type'],
                'status': vehicle['status'],
                'lat': vehicle['current_location_lat'],
                'lng': vehicle['current_location_lng'],
                'address': vehicle.get('current_location_address', '')
            })
    return jsonify(locations)

if __name__ == '__main__':
    # Initialize with mock data if database is empty
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) as count FROM equipment")
    equipment_count = cursor.fetchone()['count']
    conn.close()
    
    if equipment_count == 0:
        print("Database is empty. Generating mock data...")
        try:
            from mock_data import generate_mock_data
            generate_mock_data()
            print("✅ Mock data generated successfully!")
        except Exception as e:
            print(f"⚠️  Error generating mock data: {e}")
            print("Continuing with empty database...")
    
    print("\n" + "="*60)
    print("🏥 Medical Logistics Platform")
    print("="*60)
    print("📊 Dashboard: http://localhost:5000")
    print("🔧 Equipment: http://localhost:5000/equipment")
    print("📍 Locations: http://localhost:5000/locations")
    print("🗺️  Location Insights: http://localhost:5000/location-insights")
    print("🚗 Vehicles: http://localhost:5000/vehicles")
    print("🗺️  Vehicle Map: http://localhost:5000/vehicles/map-view")
    print("📈 Fleet Insights: http://localhost:5000/vehicles/fleet-insights")
    print("🔨 Maintenance: http://localhost:5000/maintenance")
    print("⚠️  Weather Alerts: http://localhost:5000/alerts")
    print("🚦 Traffic: http://localhost:5000/traffic")
    print("📞 Emergency Dispatch: http://localhost:5000/emergency-dispatch")
    print("="*60)
    print("\nStarting Flask server...\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)

