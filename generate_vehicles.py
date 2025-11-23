#!/usr/bin/env python3
"""
Quick script to generate vehicles with GPS coordinates for map visualization
"""
from database import MedicalLogisticsDB
import random

def generate_vehicles():
    """Generate vehicles with GPS coordinates"""
    db = MedicalLogisticsDB()
    
    # Paris area coordinates
    base_lat = 48.8566
    base_lng = 2.3522
    
    vehicle_types = ['Ambulance', 'Medical Van', 'Delivery Truck', 'Mobile Clinic']
    vehicle_statuses = ['available', 'available', 'in_use', 'available', 'maintenance']
    drivers = ['John Smith', 'Maria Garcia', 'David Johnson', 'Sarah Williams', 'Michael Brown', 
               'Emma Wilson', 'James Taylor', 'Sophie Martin', 'Lucas Brown', 'Olivia Davis']
    
    # Check existing vehicles
    existing_vehicles = db.get_all_vehicles()
    existing_ids = {v['vehicle_id'] for v in existing_vehicles}
    
    vehicles_added = 0
    for i in range(15):
        vehicle_id = f"VH-{1000 + i}"
        
        if vehicle_id in existing_ids:
            continue
        
        vehicle_type = random.choice(vehicle_types)
        
        # Create distributed pattern around Paris
        angle = (i * 360 / 15) * (3.14159 / 180)
        radius = random.uniform(0.05, 0.15)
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
            vehicles_added += 1
            
            # Add tracking history
            for j in range(5):
                movement_factor = j * 0.005
                track_lat = vehicle_data['current_location_lat'] + (random.random() - 0.5) * movement_factor
                track_lng = vehicle_data['current_location_lng'] + (random.random() - 0.5) * movement_factor
                try:
                    db.update_vehicle_location(vehicle_id_db, track_lat, track_lng, 
                                               f"Checkpoint {j+1}")
                except:
                    pass
        except Exception as e:
            print(f"Warning: Could not add vehicle {vehicle_id}: {e}")
    
    print(f"✅ Generated {vehicles_added} vehicles with GPS coordinates")
    return vehicles_added

if __name__ == '__main__':
    generate_vehicles()

