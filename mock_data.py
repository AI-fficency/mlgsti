"""
Mock Data Generator for Medical Logistics Platform
Generates comprehensive sample data for testing and demonstration
"""
from database import MedicalLogisticsDB
from qr_generator import EquipmentQRGenerator
from datetime import datetime, timedelta
import random

def generate_mock_data():
    """Generate comprehensive mock data for the platform"""
    db = MedicalLogisticsDB()
    qr_gen = EquipmentQRGenerator()
    
    print("Generating mock data...")
    
    # Sample locations
    locations_data = [
        {
            'location_code': 'ER-001',
            'name': 'Emergency Room - Main',
            'building': 'Main Building',
            'floor': 'Ground Floor',
            'room_number': 'ER-001',
            'department': 'Emergency',
            'location_type': 'Treatment Room',
            'capacity': 10
        },
        {
            'location_code': 'ER-002',
            'name': 'Emergency Room - Triage',
            'building': 'Main Building',
            'floor': 'Ground Floor',
            'room_number': 'ER-002',
            'department': 'Emergency',
            'location_type': 'Treatment Room',
            'capacity': 5
        },
        {
            'location_code': 'ICU-101',
            'name': 'Intensive Care Unit - Room 101',
            'building': 'Main Building',
            'floor': 'First Floor',
            'room_number': '101',
            'department': 'ICU',
            'location_type': 'Patient Room',
            'capacity': 2
        },
        {
            'location_code': 'ICU-102',
            'name': 'Intensive Care Unit - Room 102',
            'building': 'Main Building',
            'floor': 'First Floor',
            'room_number': '102',
            'department': 'ICU',
            'location_type': 'Patient Room',
            'capacity': 2
        },
        {
            'location_code': 'OR-201',
            'name': 'Operating Room 201',
            'building': 'Main Building',
            'floor': 'Second Floor',
            'room_number': '201',
            'department': 'Surgery',
            'location_type': 'Operating Room',
            'capacity': 1
        },
        {
            'location_code': 'OR-202',
            'name': 'Operating Room 202',
            'building': 'Main Building',
            'floor': 'Second Floor',
            'room_number': '202',
            'department': 'Surgery',
            'location_type': 'Operating Room',
            'capacity': 1
        },
        {
            'location_code': 'LAB-301',
            'name': 'Laboratory - Main',
            'building': 'Main Building',
            'floor': 'Third Floor',
            'room_number': '301',
            'department': 'Laboratory',
            'location_type': 'Laboratory',
            'capacity': 15
        },
        {
            'location_code': 'RAD-401',
            'name': 'Radiology Department',
            'building': 'Main Building',
            'floor': 'Fourth Floor',
            'room_number': '401',
            'department': 'Radiology',
            'location_type': 'Treatment Room',
            'capacity': 8
        },
        {
            'location_code': 'WARD-A101',
            'name': 'Ward A - Room 101',
            'building': 'Wing A',
            'floor': 'First Floor',
            'room_number': 'A101',
            'department': 'General Medicine',
            'location_type': 'Patient Room',
            'capacity': 4
        },
        {
            'location_code': 'STORAGE-001',
            'name': 'Medical Equipment Storage',
            'building': 'Annex Building',
            'floor': 'Ground Floor',
            'room_number': 'STOR-001',
            'department': 'Logistics',
            'location_type': 'Storage',
            'capacity': 100
        }
    ]
    
    # Add locations (check if they exist first)
    location_ids = []
    existing_locations = db.get_all_locations()
    existing_codes = {loc['location_code'] for loc in existing_locations}
    
    for loc_data in locations_data:
        if loc_data['location_code'] not in existing_codes:
            try:
                loc_id = db.add_location(loc_data)
                location_ids.append(loc_id)
            except Exception as e:
                print(f"Warning: Could not add location {loc_data['location_code']}: {e}")
        else:
            # Find existing location ID
            for loc in existing_locations:
                if loc['location_code'] == loc_data['location_code']:
                    location_ids.append(loc['id'])
                    break
    
    print(f"Processed {len(locations_data)} locations ({len([l for l in locations_data if l['location_code'] not in existing_codes])} new)")
    
    # Equipment categories and types
    equipment_templates = [
        # Diagnostic Equipment
        {'category': 'Diagnostic', 'manufacturers': ['Philips', 'GE Healthcare', 'Siemens'], 
         'items': [
             {'name': 'X-Ray Machine', 'model_prefix': 'XR-', 'cost_range': (50000, 150000)},
             {'name': 'CT Scanner', 'model_prefix': 'CT-', 'cost_range': (200000, 500000)},
             {'name': 'MRI Scanner', 'model_prefix': 'MRI-', 'cost_range': (500000, 2000000)},
             {'name': 'Ultrasound Machine', 'model_prefix': 'US-', 'cost_range': (30000, 80000)},
             {'name': 'ECG Machine', 'model_prefix': 'ECG-', 'cost_range': (5000, 15000)},
             {'name': 'Blood Pressure Monitor', 'model_prefix': 'BP-', 'cost_range': (200, 800)},
         ]},
        # Life Support
        {'category': 'Life Support', 'manufacturers': ['Medtronic', 'Philips', 'Draeger'], 
         'items': [
             {'name': 'Ventilator', 'model_prefix': 'VENT-', 'cost_range': (15000, 40000)},
             {'name': 'Defibrillator', 'model_prefix': 'DEF-', 'cost_range': (8000, 25000)},
             {'name': 'Infusion Pump', 'model_prefix': 'INF-', 'cost_range': (2000, 6000)},
             {'name': 'Patient Monitor', 'model_prefix': 'MON-', 'cost_range': (5000, 15000)},
             {'name': 'Oxygen Concentrator', 'model_prefix': 'O2-', 'cost_range': (1000, 3000)},
         ]},
        # Monitoring
        {'category': 'Monitoring', 'manufacturers': ['Philips', 'GE Healthcare', 'Mindray'], 
         'items': [
             {'name': 'Vital Signs Monitor', 'model_prefix': 'VSM-', 'cost_range': (3000, 10000)},
             {'name': 'Pulse Oximeter', 'model_prefix': 'POX-', 'cost_range': (300, 1500)},
             {'name': 'Cardiac Monitor', 'model_prefix': 'CM-', 'cost_range': (5000, 20000)},
             {'name': 'Temperature Monitor', 'model_prefix': 'TEMP-', 'cost_range': (200, 800)},
         ]},
        # Surgical
        {'category': 'Surgical', 'manufacturers': ['Stryker', 'Medtronic', 'Olympus'], 
         'items': [
             {'name': 'Surgical Table', 'model_prefix': 'ST-', 'cost_range': (10000, 30000)},
             {'name': 'Surgical Light', 'model_prefix': 'SL-', 'cost_range': (2000, 8000)},
             {'name': 'Electrosurgical Unit', 'model_prefix': 'ESU-', 'cost_range': (5000, 15000)},
             {'name': 'Endoscope', 'model_prefix': 'ENDO-', 'cost_range': (15000, 50000)},
         ]},
        # Therapeutic
        {'category': 'Therapeutic', 'manufacturers': ['Baxter', 'Fresenius', 'B. Braun'], 
         'items': [
             {'name': 'Dialysis Machine', 'model_prefix': 'DIA-', 'cost_range': (20000, 50000)},
             {'name': 'Anesthesia Machine', 'model_prefix': 'ANES-', 'cost_range': (30000, 80000)},
             {'name': 'Physical Therapy Equipment', 'model_prefix': 'PT-', 'cost_range': (2000, 10000)},
         ]},
        # Laboratory
        {'category': 'Laboratory', 'manufacturers': ['Roche', 'Abbott', 'Siemens'], 
         'items': [
             {'name': 'Blood Analyzer', 'model_prefix': 'BA-', 'cost_range': (15000, 40000)},
             {'name': 'Centrifuge', 'model_prefix': 'CENT-', 'cost_range': (2000, 8000)},
             {'name': 'Microscope', 'model_prefix': 'MIC-', 'cost_range': (3000, 15000)},
             {'name': 'Autoclave', 'model_prefix': 'AUTO-', 'cost_range': (5000, 20000)},
         ]},
        # Imaging
        {'category': 'Imaging', 'manufacturers': ['Philips', 'GE Healthcare', 'Siemens'], 
         'items': [
             {'name': 'Portable X-Ray', 'model_prefix': 'PX-', 'cost_range': (40000, 100000)},
             {'name': 'Mammography Machine', 'model_prefix': 'MAM-', 'cost_range': (80000, 200000)},
             {'name': 'Fluoroscopy System', 'model_prefix': 'FLU-', 'cost_range': (100000, 300000)},
         ]},
    ]
    
    # Generate equipment
    equipment_count = 0
    equipment_ids = []
    statuses = ['active', 'active', 'active', 'maintenance', 'active']  # Mostly active
    
    for category_data in equipment_templates:
        for item_template in category_data['items']:
            # Generate 2-4 items per type
            num_items = random.randint(2, 4)
            for i in range(num_items):
                equipment_id = f"{item_template['model_prefix']}{random.randint(1000, 9999)}"
                manufacturer = random.choice(category_data['manufacturers'])
                model = f"{item_template['model_prefix']}{random.randint(100, 999)}"
                serial_number = f"SN{random.randint(100000, 999999)}"
                
                # Purchase date within last 5 years
                purchase_date = datetime.now() - timedelta(days=random.randint(0, 1825))
                purchase_cost = random.uniform(*item_template['cost_range'])
                
                # Warranty expiry (1-3 years from purchase)
                warranty_expiry = purchase_date + timedelta(days=random.randint(365, 1095))
                
                status = random.choice(statuses)
                location_id = random.choice(location_ids) if random.random() > 0.1 else None  # 10% without location
                
                equipment_data = {
                    'equipment_id': equipment_id,
                    'name': item_template['name'],
                    'category': category_data['category'],
                    'manufacturer': manufacturer,
                    'model': model,
                    'serial_number': serial_number,
                    'purchase_date': purchase_date.date().isoformat(),
                    'purchase_cost': round(purchase_cost, 2),
                    'warranty_expiry': warranty_expiry.date().isoformat(),
                    'status': status,
                    'current_location_id': location_id,
                    'notes': f"Standard {item_template['name'].lower()} for {category_data['category'].lower()} use."
                }
                
                # Generate QR code
                qr_path = qr_gen.generate_qr_code(
                    equipment_id,
                    item_template['name'],
                    {
                        'category': category_data['category'],
                        'serial': serial_number
                    }
                )
                equipment_data['qr_code_path'] = qr_path
                
                # Add to database
                eq_id = db.add_equipment(equipment_data)
                equipment_ids.append(eq_id)
                equipment_count += 1
    
    print(f"Added {equipment_count} equipment items")
    
    # Generate maintenance records
    maintenance_types = ['Preventive', 'Corrective', 'Calibration', 'Inspection', 'Repair']
    technicians = ['Dr. Smith', 'John Martinez', 'Sarah Johnson', 'Mike Chen', 'Emily Davis']
    maintenance_count = 0
    
    for eq_id in equipment_ids[:len(equipment_ids)//2]:  # Maintenance for half the equipment
        # Past maintenance
        num_past = random.randint(1, 3)
        for _ in range(num_past):
            maint_type = random.choice(maintenance_types)
            scheduled_date = datetime.now() - timedelta(days=random.randint(30, 365))
            performed_date = scheduled_date + timedelta(days=random.randint(0, 7))
            
            maintenance_data = {
                'equipment_id': eq_id,
                'maintenance_type': maint_type,
                'scheduled_date': scheduled_date.date().isoformat(),
                'performed_date': performed_date.date().isoformat(),
                'technician_name': random.choice(technicians),
                'cost': round(random.uniform(100, 2000), 2),
                'description': f"{maint_type} maintenance performed",
                'status': 'completed'
            }
            
            db.add_maintenance(maintenance_data)
            maintenance_count += 1
        
        # Upcoming maintenance
        if random.random() > 0.3:  # 70% have upcoming maintenance
            scheduled_date = datetime.now() + timedelta(days=random.randint(1, 90))
            next_date = scheduled_date + timedelta(days=random.randint(180, 365))
            
            maintenance_data = {
                'equipment_id': eq_id,
                'maintenance_type': 'Preventive',
                'scheduled_date': scheduled_date.date().isoformat(),
                'technician_name': random.choice(technicians),
                'description': 'Scheduled preventive maintenance',
                'status': 'scheduled',
                'next_maintenance_date': next_date.date().isoformat()
            }
            
            db.add_maintenance(maintenance_data)
            maintenance_count += 1
    
    print(f"Added {maintenance_count} maintenance records")
    
    # Generate movement history
    movement_count = 0
    staff_members = ['Nurse Johnson', 'Dr. Williams', 'Tech Martinez', 'Admin Smith', 'Logistics Team']
    
    for eq_id in equipment_ids[:len(equipment_ids)//3]:  # Movement for 1/3 of equipment
        num_movements = random.randint(1, 4)
        current_location = None
        
        for _ in range(num_movements):
            from_location = current_location
            to_location = random.choice(location_ids)
            
            if from_location == to_location:
                continue
            
            moved_date = datetime.now() - timedelta(days=random.randint(1, 180))
            
            movement_data = {
                'equipment_id': eq_id,
                'from_location_id': from_location,
                'to_location_id': to_location,
                'moved_by': random.choice(staff_members),
                'reason': random.choice([
                    'Routine transfer',
                    'Maintenance required',
                    'Patient care',
                    'Department relocation',
                    'Storage reorganization'
                ])
            }
            
            # Update movement timestamp manually
            conn = db.get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO movement_history (
                    equipment_id, from_location_id, to_location_id, moved_by, reason, moved_at
                ) VALUES (?, ?, ?, ?, ?, ?)
            """, (
                movement_data['equipment_id'],
                movement_data['from_location_id'],
                movement_data['to_location_id'],
                movement_data['moved_by'],
                movement_data['reason'],
                moved_date.isoformat()
            ))
            
            # Update equipment location
            cursor.execute("""
                UPDATE equipment 
                SET current_location_id = ?, updated_at = ?
                WHERE id = ?
            """, (to_location, datetime.now().isoformat(), eq_id))
            
            conn.commit()
            conn.close()
            
            current_location = to_location
            movement_count += 1
    
    print(f"Added {movement_count} movement records")
    
    # Generate vehicles with diverse locations for better map visualization
    vehicle_types = ['Ambulance', 'Medical Van', 'Delivery Truck', 'Mobile Clinic']
    vehicle_statuses = ['available', 'available', 'in_use', 'available', 'maintenance']
    drivers = ['John Smith', 'Maria Garcia', 'David Johnson', 'Sarah Williams', 'Michael Brown', 
               'Emma Wilson', 'James Taylor', 'Sophie Martin']
    
    # Paris area coordinates for better distribution
    base_lat = 48.8566  # Paris center
    base_lng = 2.3522
    
    # Create more vehicles with better geographic distribution
    vehicles_data = []
    for i in range(15):  # Increased to 15 vehicles
        vehicle_id = f"VH-{1000 + i}"
        vehicle_type = random.choice(vehicle_types)
        
        # Create a more distributed pattern around Paris
        angle = (i * 360 / 15) * (3.14159 / 180)  # Distribute in a circle
        radius = random.uniform(0.05, 0.15)  # 5-15km radius
        lat_offset = radius * random.choice([-1, 1]) * random.uniform(0.5, 1.0)
        lng_offset = radius * random.choice([-1, 1]) * random.uniform(0.5, 1.0)
        
        vehicle_data = {
            'vehicle_id': vehicle_id,
            'name': f"{vehicle_type} {i+1}",
            'vehicle_type': vehicle_type,
            'license_plate': f"MED-{random.randint(100, 999)}",
            'driver_name': random.choice(drivers),
            'current_location_lat': base_lat + lat_offset,
            'current_location_lng': base_lng + lng_offset,
            'current_location_address': f"{random.choice(['Avenue', 'Rue', 'Boulevard', 'Place'])} {random.choice(['de la République', 'des Champs-Élysées', 'de Rivoli', 'Saint-Germain', 'de la Bastille'])} {random.randint(1, 200)}, Paris",
            'status': random.choice(vehicle_statuses),
            'notes': f"Standard {vehicle_type.lower()} for medical transport"
        }
        
        try:
            vehicle_id_db = db.add_vehicle(vehicle_data)
            vehicles_data.append(vehicle_id_db)
            
            # Add tracking history with movement pattern
            for j in range(8):  # More tracking points
                # Simulate movement along a route
                movement_factor = j * 0.005
                track_lat = vehicle_data['current_location_lat'] + (random.random() - 0.5) * movement_factor
                track_lng = vehicle_data['current_location_lng'] + (random.random() - 0.5) * movement_factor
                db.update_vehicle_location(vehicle_id_db, track_lat, track_lng, 
                                           f"Checkpoint {j+1} - {random.choice(['Hospital', 'Clinic', 'Base', 'Emergency'])}")
        except Exception as e:
            print(f"Warning: Could not add vehicle {vehicle_id}: {e}")
    
    print(f"Added {len(vehicles_data)} vehicles with GPS coordinates")
    
    # Generate weather alerts
    try:
        from weather_service import WeatherAlertService
        weather_service = WeatherAlertService()
        
        alert_count = 0
        for location in locations_data[:5]:  # Add alerts for first 5 locations
            # Get mock alerts
            alerts = weather_service.get_weather_alerts(48.8566, 2.3522)
            for alert in alerts:
                alert['location_name'] = location['name']
                # Convert datetime to string if needed
                if isinstance(alert.get('start_time'), datetime):
                    alert['start_time'] = alert['start_time'].isoformat()
                if isinstance(alert.get('end_time'), datetime):
                    alert['end_time'] = alert['end_time'].isoformat()
                
                alert_id = db.add_weather_alert(alert)
                alert_count += 1
                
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
        
        print(f"Added {alert_count} weather alerts with responses")
    except Exception as e:
        print(f"Warning: Could not generate weather alerts: {e}")
        alert_count = 0
    
    # Generate traffic incidents
    try:
        from weather_service import TrafficService
        traffic_service = TrafficService()
        
        traffic_count = 0
        for location in locations_data[:3]:
            incidents = traffic_service.get_traffic_incidents(48.8566, 2.3522)
            for incident in incidents:
                incident['location_address'] = location['name']
                # Convert datetime to string if needed
                if isinstance(incident.get('reported_at'), datetime):
                    incident['reported_at'] = incident['reported_at'].isoformat()
                db.add_traffic_incident(incident)
                traffic_count += 1
        
        print(f"Added {traffic_count} traffic incidents")
    except Exception as e:
        print(f"Warning: Could not generate traffic incidents: {e}")
        traffic_count = 0
    
    # Generate location insights
    insights_count = 0
    for location in locations_data:
        insights_data = {
            'latitude': 48.8566 + (random.random() - 0.5) * 0.1,
            'longitude': 2.3522 + (random.random() - 0.5) * 0.1,
            'address': f"{location['building']}, {location['floor']}, {location['room_number']}",
            'weather_risk_level': random.choice(['low', 'medium', 'high']),
            'traffic_risk_level': random.choice(['low', 'medium', 'high']),
            'accessibility_score': random.randint(60, 100)
        }
        # Find location ID
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM locations WHERE location_code = ?", (location['location_code'],))
        loc_row = cursor.fetchone()
        conn.close()
        
        if loc_row:
            db.update_location_insights(loc_row['id'], insights_data)
            insights_count += 1
    
    print(f"Added {insights_count} location insights")
    
    print("\n✅ Mock data generation complete!")
    print(f"   - {len(locations_data)} locations")
    print(f"   - {equipment_count} equipment items")
    print(f"   - {maintenance_count} maintenance records")
    print(f"   - {movement_count} movement records")
    print(f"   - {len(vehicles_data)} vehicles")
    print(f"   - {alert_count} weather alerts")
    print(f"   - {traffic_count} traffic incidents")
    print(f"   - {insights_count} location insights")

if __name__ == '__main__':
    generate_mock_data()

