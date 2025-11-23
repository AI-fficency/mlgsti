"""
SQLite Database Setup and Management for Medical Logistics Platform
"""
import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict, Any

class MedicalLogisticsDB:
    def __init__(self, db_path: str = "medical_logistics.db"):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Initialize database with all required tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Equipment table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS equipment (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                equipment_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                manufacturer TEXT,
                model TEXT,
                serial_number TEXT UNIQUE,
                purchase_date DATE,
                purchase_cost REAL,
                warranty_expiry DATE,
                status TEXT NOT NULL DEFAULT 'active',
                current_location_id INTEGER,
                qr_code_path TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (current_location_id) REFERENCES locations(id)
            )
        """)
        
        # Locations table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                location_code TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                building TEXT,
                floor TEXT,
                room_number TEXT,
                department TEXT,
                location_type TEXT NOT NULL,
                capacity INTEGER,
                current_occupancy INTEGER DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'active',
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Maintenance records table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS maintenance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                equipment_id INTEGER NOT NULL,
                maintenance_type TEXT NOT NULL,
                scheduled_date DATE,
                performed_date DATE,
                technician_name TEXT,
                cost REAL,
                description TEXT,
                status TEXT NOT NULL DEFAULT 'scheduled',
                next_maintenance_date DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (equipment_id) REFERENCES equipment(id)
            )
        """)
        
        # Equipment movement history
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS movement_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                equipment_id INTEGER NOT NULL,
                from_location_id INTEGER,
                to_location_id INTEGER NOT NULL,
                moved_by TEXT,
                reason TEXT,
                moved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (equipment_id) REFERENCES equipment(id),
                FOREIGN KEY (from_location_id) REFERENCES locations(id),
                FOREIGN KEY (to_location_id) REFERENCES locations(id)
            )
        """)
        
        # Inventory levels (for consumables)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_name TEXT NOT NULL,
                category TEXT NOT NULL,
                unit TEXT NOT NULL,
                current_stock INTEGER NOT NULL DEFAULT 0,
                min_stock_level INTEGER NOT NULL DEFAULT 0,
                max_stock_level INTEGER,
                supplier TEXT,
                unit_cost REAL,
                location_id INTEGER,
                expiry_date DATE,
                batch_number TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (location_id) REFERENCES locations(id)
            )
        """)
        
        # Staff assignments
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS staff_assignments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                equipment_id INTEGER NOT NULL,
                staff_name TEXT NOT NULL,
                staff_role TEXT,
                assigned_date DATE NOT NULL,
                return_date DATE,
                status TEXT NOT NULL DEFAULT 'active',
                notes TEXT,
                FOREIGN KEY (equipment_id) REFERENCES equipment(id)
            )
        """)
        
        # Vehicles table for tracking medical vehicles
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vehicles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                vehicle_type TEXT NOT NULL,
                license_plate TEXT UNIQUE,
                driver_name TEXT,
                current_location_lat REAL,
                current_location_lng REAL,
                current_location_address TEXT,
                status TEXT NOT NULL DEFAULT 'available',
                last_update TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Vehicle tracking history
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vehicle_tracking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle_id INTEGER NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                address TEXT,
                speed REAL,
                heading REAL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (vehicle_id) REFERENCES vehicles(id)
            )
        """)
        
        # Weather alerts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS weather_alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                alert_type TEXT NOT NULL,
                severity TEXT NOT NULL,
                location_lat REAL,
                location_lng REAL,
                location_name TEXT,
                description TEXT,
                start_time TIMESTAMP,
                end_time TIMESTAMP,
                status TEXT NOT NULL DEFAULT 'active',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Traffic incidents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS traffic_incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                incident_type TEXT NOT NULL,
                location_lat REAL,
                location_lng REAL,
                location_address TEXT,
                description TEXT,
                severity TEXT,
                status TEXT NOT NULL DEFAULT 'active',
                reported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                resolved_at TIMESTAMP
            )
        """)
        
        # Location insights (enhanced location data with GPS)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS location_insights (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                location_id INTEGER NOT NULL,
                latitude REAL,
                longitude REAL,
                address TEXT,
                weather_risk_level TEXT,
                traffic_risk_level TEXT,
                accessibility_score INTEGER,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (location_id) REFERENCES locations(id)
            )
        """)
        
        # Alert responses (adaptive recommendations)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alert_responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                alert_id INTEGER NOT NULL,
                alert_type TEXT NOT NULL,
                response_type TEXT NOT NULL,
                recommendation TEXT NOT NULL,
                priority TEXT NOT NULL,
                affected_locations TEXT,
                affected_vehicles TEXT,
                status TEXT NOT NULL DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                acknowledged_at TIMESTAMP,
                FOREIGN KEY (alert_id) REFERENCES weather_alerts(id)
            )
        """)
        
        # Create indexes for better performance
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_equipment_location ON equipment(current_location_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_equipment_status ON equipment(status)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_maintenance_equipment ON maintenance(equipment_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_maintenance_status ON maintenance(status)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_movement_equipment ON movement_history(equipment_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_inventory_location ON inventory(location_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_vehicle_tracking ON vehicle_tracking(vehicle_id, timestamp)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_weather_alerts ON weather_alerts(status, alert_type)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_traffic_incidents ON traffic_incidents(status, location_lat, location_lng)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_location_insights ON location_insights(location_id)")
        
        conn.commit()
        conn.close()
    
    # Equipment CRUD operations
    def add_equipment(self, equipment_data: Dict[str, Any]) -> int:
        """Add new equipment"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO equipment (
                equipment_id, name, category, manufacturer, model, serial_number,
                purchase_date, purchase_cost, warranty_expiry, status,
                current_location_id, qr_code_path, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            equipment_data.get('equipment_id'),
            equipment_data.get('name'),
            equipment_data.get('category'),
            equipment_data.get('manufacturer'),
            equipment_data.get('model'),
            equipment_data.get('serial_number'),
            equipment_data.get('purchase_date'),
            equipment_data.get('purchase_cost'),
            equipment_data.get('warranty_expiry'),
            equipment_data.get('status', 'active'),
            equipment_data.get('current_location_id'),
            equipment_data.get('qr_code_path'),
            equipment_data.get('notes')
        ))
        
        equipment_db_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return equipment_db_id
    
    def get_equipment(self, equipment_id: Optional[int] = None, equipment_code: Optional[str] = None) -> Optional[Dict]:
        """Get equipment by ID or code"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if equipment_id:
            cursor.execute("SELECT * FROM equipment WHERE id = ?", (equipment_id,))
        elif equipment_code:
            cursor.execute("SELECT * FROM equipment WHERE equipment_id = ?", (equipment_code,))
        else:
            conn.close()
            return None
        
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_all_equipment(self, status: Optional[str] = None) -> List[Dict]:
        """Get all equipment, optionally filtered by status"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if status:
            cursor.execute("SELECT * FROM equipment WHERE status = ? ORDER BY name", (status,))
        else:
            cursor.execute("SELECT * FROM equipment ORDER BY name")
        
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def update_equipment(self, equipment_id: int, updates: Dict[str, Any]) -> bool:
        """Update equipment information"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Build dynamic update query
        update_fields = []
        values = []
        for key, value in updates.items():
            if key != 'id':
                update_fields.append(f"{key} = ?")
                values.append(value)
        
        if not update_fields:
            conn.close()
            return False
        
        update_fields.append("updated_at = ?")
        values.append(datetime.now().isoformat())
        values.append(equipment_id)
        
        query = f"UPDATE equipment SET {', '.join(update_fields)} WHERE id = ?"
        cursor.execute(query, values)
        conn.commit()
        conn.close()
        return cursor.rowcount > 0
    
    def delete_equipment(self, equipment_id: int) -> bool:
        """Soft delete equipment (set status to deleted)"""
        return self.update_equipment(equipment_id, {'status': 'deleted'})
    
    # Location operations
    def add_location(self, location_data: Dict[str, Any]) -> int:
        """Add new location"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO locations (
                location_code, name, building, floor, room_number,
                department, location_type, capacity, status, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            location_data.get('location_code'),
            location_data.get('name'),
            location_data.get('building'),
            location_data.get('floor'),
            location_data.get('room_number'),
            location_data.get('department'),
            location_data.get('location_type'),
            location_data.get('capacity'),
            location_data.get('status', 'active'),
            location_data.get('notes')
        ))
        
        location_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return location_id
    
    def get_all_locations(self) -> List[Dict]:
        """Get all locations"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM locations WHERE status = 'active' ORDER BY name")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # Maintenance operations
    def add_maintenance(self, maintenance_data: Dict[str, Any]) -> int:
        """Add maintenance record"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO maintenance (
                equipment_id, maintenance_type, scheduled_date, performed_date,
                technician_name, cost, description, status, next_maintenance_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            maintenance_data.get('equipment_id'),
            maintenance_data.get('maintenance_type'),
            maintenance_data.get('scheduled_date'),
            maintenance_data.get('performed_date'),
            maintenance_data.get('technician_name'),
            maintenance_data.get('cost'),
            maintenance_data.get('description'),
            maintenance_data.get('status', 'scheduled'),
            maintenance_data.get('next_maintenance_date')
        ))
        
        maintenance_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return maintenance_id
    
    def get_maintenance_by_equipment(self, equipment_id: int) -> List[Dict]:
        """Get all maintenance records for equipment"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM maintenance 
            WHERE equipment_id = ? 
            ORDER BY scheduled_date DESC
        """, (equipment_id,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_upcoming_maintenance(self, days_ahead: int = 30) -> List[Dict]:
        """Get upcoming maintenance within specified days"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT m.*, e.name as equipment_name, e.equipment_id as equipment_code
            FROM maintenance m
            JOIN equipment e ON m.equipment_id = e.id
            WHERE m.status = 'scheduled' 
            AND m.scheduled_date <= date('now', '+' || ? || ' days')
            ORDER BY m.scheduled_date
        """, (days_ahead,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # Movement history
    def record_movement(self, movement_data: Dict[str, Any]) -> int:
        """Record equipment movement"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO movement_history (
                equipment_id, from_location_id, to_location_id, moved_by, reason
            ) VALUES (?, ?, ?, ?, ?)
        """, (
            movement_data.get('equipment_id'),
            movement_data.get('from_location_id'),
            movement_data.get('to_location_id'),
            movement_data.get('moved_by'),
            movement_data.get('reason')
        ))
        
        # Update equipment location
        cursor.execute("""
            UPDATE equipment 
            SET current_location_id = ?, updated_at = ?
            WHERE id = ?
        """, (
            movement_data.get('to_location_id'),
            datetime.now().isoformat(),
            movement_data.get('equipment_id')
        ))
        
        movement_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return movement_id
    
    def get_movement_history(self, equipment_id: Optional[int] = None) -> List[Dict]:
        """Get movement history"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if equipment_id:
            cursor.execute("""
                SELECT mh.*, 
                       l1.name as from_location_name,
                       l2.name as to_location_name,
                       e.name as equipment_name
                FROM movement_history mh
                LEFT JOIN locations l1 ON mh.from_location_id = l1.id
                JOIN locations l2 ON mh.to_location_id = l2.id
                JOIN equipment e ON mh.equipment_id = e.id
                WHERE mh.equipment_id = ?
                ORDER BY mh.moved_at DESC
            """, (equipment_id,))
        else:
            cursor.execute("""
                SELECT mh.*, 
                       l1.name as from_location_name,
                       l2.name as to_location_name,
                       e.name as equipment_name
                FROM movement_history mh
                LEFT JOIN locations l1 ON mh.from_location_id = l1.id
                JOIN locations l2 ON mh.to_location_id = l2.id
                JOIN equipment e ON mh.equipment_id = e.id
                ORDER BY mh.moved_at DESC
                LIMIT 100
            """)
        
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # Dashboard statistics
    def get_dashboard_stats(self) -> Dict[str, Any]:
        """Get dashboard statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        # Total equipment
        cursor.execute("SELECT COUNT(*) as count FROM equipment WHERE status = 'active'")
        stats['total_equipment'] = cursor.fetchone()['count']
        
        # Equipment by status
        cursor.execute("""
            SELECT status, COUNT(*) as count 
            FROM equipment 
            GROUP BY status
        """)
        stats['equipment_by_status'] = {row['status']: row['count'] for row in cursor.fetchall()}
        
        # Equipment by category
        cursor.execute("""
            SELECT category, COUNT(*) as count 
            FROM equipment 
            WHERE status = 'active'
            GROUP BY category
        """)
        stats['equipment_by_category'] = {row['category']: row['count'] for row in cursor.fetchall()}
        
        # Upcoming maintenance count
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM maintenance 
            WHERE status = 'scheduled' 
            AND scheduled_date <= date('now', '+30 days')
        """)
        stats['upcoming_maintenance'] = cursor.fetchone()['count']
        
        # Overdue maintenance
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM maintenance 
            WHERE status = 'scheduled' 
            AND scheduled_date < date('now')
        """)
        stats['overdue_maintenance'] = cursor.fetchone()['count']
        
        # Total locations
        cursor.execute("SELECT COUNT(*) as count FROM locations WHERE status = 'active'")
        stats['total_locations'] = cursor.fetchone()['count']
        
        # Equipment without location
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM equipment 
            WHERE status = 'active' AND current_location_id IS NULL
        """)
        stats['equipment_without_location'] = cursor.fetchone()['count']
        
        # Recent movements (last 7 days)
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM movement_history 
            WHERE moved_at >= date('now', '-7 days')
        """)
        stats['recent_movements'] = cursor.fetchone()['count']
        
        # Total inventory items
        cursor.execute("SELECT COUNT(*) as count FROM inventory")
        stats['total_inventory_items'] = cursor.fetchone()['count']
        
        # Low stock items
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM inventory 
            WHERE current_stock <= min_stock_level
        """)
        stats['low_stock_items'] = cursor.fetchone()['count']
        
        conn.close()
        return stats
    
    # Vehicle operations
    def add_vehicle(self, vehicle_data: Dict[str, Any]) -> int:
        """Add new vehicle"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO vehicles (
                vehicle_id, name, vehicle_type, license_plate, driver_name,
                current_location_lat, current_location_lng, current_location_address,
                status, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            vehicle_data.get('vehicle_id'),
            vehicle_data.get('name'),
            vehicle_data.get('vehicle_type'),
            vehicle_data.get('license_plate'),
            vehicle_data.get('driver_name'),
            vehicle_data.get('current_location_lat'),
            vehicle_data.get('current_location_lng'),
            vehicle_data.get('current_location_address'),
            vehicle_data.get('status', 'available'),
            vehicle_data.get('notes')
        ))
        
        vehicle_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return vehicle_id
    
    def get_all_vehicles(self) -> List[Dict]:
        """Get all vehicles"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM vehicles ORDER BY name")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def update_vehicle_location(self, vehicle_id: int, lat: float, lng: float, address: str = None):
        """Update vehicle location"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE vehicles 
            SET current_location_lat = ?, current_location_lng = ?,
                current_location_address = ?, last_update = ?
            WHERE id = ?
        """, (lat, lng, address, datetime.now().isoformat(), vehicle_id))
        
        # Record in tracking history
        cursor.execute("""
            INSERT INTO vehicle_tracking (vehicle_id, latitude, longitude, address)
            VALUES (?, ?, ?, ?)
        """, (vehicle_id, lat, lng, address))
        
        conn.commit()
        conn.close()
    
    # Weather alerts operations
    def add_weather_alert(self, alert_data: Dict[str, Any]) -> int:
        """Add weather alert"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO weather_alerts (
                alert_type, severity, location_lat, location_lng, location_name,
                description, start_time, end_time, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            alert_data.get('type'),
            alert_data.get('severity'),
            alert_data.get('location_lat'),
            alert_data.get('location_lng'),
            alert_data.get('location_name'),
            alert_data.get('description'),
            alert_data.get('start_time'),
            alert_data.get('end_time'),
            alert_data.get('status', 'active')
        ))
        
        alert_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return alert_id
    
    def get_active_weather_alerts(self) -> List[Dict]:
        """Get active weather alerts"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM weather_alerts 
            WHERE status = 'active' AND (end_time IS NULL OR end_time > datetime('now'))
            ORDER BY severity DESC, created_at DESC
        """)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # Traffic incidents operations
    def add_traffic_incident(self, incident_data: Dict[str, Any]) -> int:
        """Add traffic incident"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO traffic_incidents (
                incident_type, location_lat, location_lng, location_address,
                description, severity, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            incident_data.get('type'),
            incident_data.get('location_lat'),
            incident_data.get('location_lng'),
            incident_data.get('location_address'),
            incident_data.get('description'),
            incident_data.get('severity'),
            incident_data.get('status', 'active')
        ))
        
        incident_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return incident_id
    
    def get_active_traffic_incidents(self) -> List[Dict]:
        """Get active traffic incidents"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM traffic_incidents 
            WHERE status = 'active'
            ORDER BY severity DESC, reported_at DESC
        """)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # Location insights operations
    def update_location_insights(self, location_id: int, insights_data: Dict[str, Any]):
        """Update location insights"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Check if insights exist
        cursor.execute("SELECT id FROM location_insights WHERE location_id = ?", (location_id,))
        existing = cursor.fetchone()
        
        if existing:
            cursor.execute("""
                UPDATE location_insights 
                SET latitude = ?, longitude = ?, address = ?,
                    weather_risk_level = ?, traffic_risk_level = ?,
                    accessibility_score = ?, last_updated = ?
                WHERE location_id = ?
            """, (
                insights_data.get('latitude'),
                insights_data.get('longitude'),
                insights_data.get('address'),
                insights_data.get('weather_risk_level'),
                insights_data.get('traffic_risk_level'),
                insights_data.get('accessibility_score'),
                datetime.now().isoformat(),
                location_id
            ))
        else:
            cursor.execute("""
                INSERT INTO location_insights (
                    location_id, latitude, longitude, address,
                    weather_risk_level, traffic_risk_level, accessibility_score
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                location_id,
                insights_data.get('latitude'),
                insights_data.get('longitude'),
                insights_data.get('address'),
                insights_data.get('weather_risk_level'),
                insights_data.get('traffic_risk_level'),
                insights_data.get('accessibility_score')
            ))
        
        conn.commit()
        conn.close()
    
    def get_location_insights(self, location_id: int) -> Optional[Dict]:
        """Get location insights"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM location_insights WHERE location_id = ?", (location_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    # Alert responses operations
    def add_alert_response(self, response_data: Dict[str, Any]) -> int:
        """Add alert response recommendation"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO alert_responses (
                alert_id, alert_type, response_type, recommendation,
                priority, affected_locations, affected_vehicles, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            response_data.get('alert_id'),
            response_data.get('alert_type'),
            response_data.get('response_type'),
            response_data.get('recommendation'),
            response_data.get('priority'),
            response_data.get('affected_locations'),
            response_data.get('affected_vehicles'),
            response_data.get('status', 'pending')
        ))
        
        response_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return response_id
    
    def get_alert_responses(self, alert_id: Optional[int] = None) -> List[Dict]:
        """Get alert responses"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if alert_id:
            cursor.execute("SELECT * FROM alert_responses WHERE alert_id = ? ORDER BY priority DESC", (alert_id,))
        else:
            cursor.execute("SELECT * FROM alert_responses WHERE status = 'pending' ORDER BY priority DESC, created_at DESC")
        
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

