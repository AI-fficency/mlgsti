"""
Translation system for Medical Logistics Platform
Supports English, French, and German
"""
from flask import session, request

# Translation dictionaries
TRANSLATIONS = {
    'en': {
        # Navigation
        'nav_dashboard': 'Dashboard',
        'nav_equipment': 'Equipment',
        'nav_locations': 'Locations',
        'nav_location_insights': 'Location Insights',
        'nav_vehicles': 'Vehicles',
        'nav_maintenance': 'Maintenance',
        'nav_weather_alerts': 'Weather Alerts',
        'nav_traffic': 'Traffic',
        'nav_emergency_dispatch': 'Emergency Dispatch',
        'nav_search': 'Search',
        
        # Common
        'add': 'Add',
        'edit': 'Edit',
        'delete': 'Delete',
        'save': 'Save',
        'cancel': 'Cancel',
        'search': 'Search',
        'filter': 'Filter',
        'status': 'Status',
        'actions': 'Actions',
        'view': 'View',
        'back': 'Back',
        'close': 'Close',
        
        # Dashboard
        'dashboard_title': 'Dashboard',
        'total_equipment': 'Total Equipment',
        'total_locations': 'Total Locations',
        'upcoming_maintenance': 'Upcoming Maintenance',
        'overdue_maintenance': 'Overdue Maintenance',
        'active_items': 'Active items',
        'active_locations': 'Active locations',
        'next_30_days': 'Next 30 days',
        'requires_attention': 'Requires attention',
        
        # Equipment
        'equipment': 'Equipment',
        'equipment_id': 'Equipment ID',
        'equipment_name': 'Name',
        'category': 'Category',
        'manufacturer': 'Manufacturer',
        'model': 'Model',
        'serial_number': 'Serial Number',
        'current_location': 'Current Location',
        'not_assigned': 'Not Assigned',
        
        # Vehicles
        'vehicles': 'Vehicles',
        'vehicle_id': 'Vehicle ID',
        'vehicle_type': 'Type',
        'driver': 'Driver',
        'license_plate': 'License Plate',
        'available': 'Available',
        'in_use': 'In Use',
        'maintenance': 'Maintenance',
        
        # Alerts
        'weather_alerts': 'Weather Alerts',
        'flood': 'Flood',
        'rain': 'Rain',
        'wind': 'Wind',
        'heatwave': 'Heatwave',
        'severity': 'Severity',
        'high': 'High',
        'moderate': 'Moderate',
        'low': 'Low',
        'critical': 'Critical',
        
        # Emergency
        'emergency_dispatch': 'Emergency Dispatch',
        'emergency_type': 'Emergency Type',
        'location': 'Location',
        'description': 'Description',
        'required_actions': 'Required Actions',
        'send': 'Send',
        
        # Traffic
        'traffic': 'Traffic',
        'traffic_incidents': 'Traffic Incidents',
        'traffic_news': 'Traffic News',
        'accident': 'Accident',
        'road_closure': 'Road Closure',
        'construction': 'Construction',
        'congestion': 'Congestion',
    },
    'fr': {
        # Navigation
        'nav_dashboard': 'Tableau de bord',
        'nav_equipment': 'Équipement',
        'nav_locations': 'Emplacements',
        'nav_location_insights': 'Analyse des emplacements',
        'nav_vehicles': 'Véhicules',
        'nav_maintenance': 'Maintenance',
        'nav_weather_alerts': 'Alertes météo',
        'nav_traffic': 'Trafic',
        'nav_emergency_dispatch': 'Dispatch d\'urgence',
        'nav_search': 'Rechercher',
        
        # Common
        'add': 'Ajouter',
        'edit': 'Modifier',
        'delete': 'Supprimer',
        'save': 'Enregistrer',
        'cancel': 'Annuler',
        'search': 'Rechercher',
        'filter': 'Filtrer',
        'status': 'Statut',
        'actions': 'Actions',
        'view': 'Voir',
        'back': 'Retour',
        'close': 'Fermer',
        
        # Dashboard
        'dashboard_title': 'Tableau de bord',
        'total_equipment': 'Équipement total',
        'total_locations': 'Emplacements totaux',
        'upcoming_maintenance': 'Maintenance à venir',
        'overdue_maintenance': 'Maintenance en retard',
        'active_items': 'Articles actifs',
        'active_locations': 'Emplacements actifs',
        'next_30_days': '30 prochains jours',
        'requires_attention': 'Nécessite une attention',
        
        # Equipment
        'equipment': 'Équipement',
        'equipment_id': 'ID équipement',
        'equipment_name': 'Nom',
        'category': 'Catégorie',
        'manufacturer': 'Fabricant',
        'model': 'Modèle',
        'serial_number': 'Numéro de série',
        'current_location': 'Emplacement actuel',
        'not_assigned': 'Non assigné',
        
        # Vehicles
        'vehicles': 'Véhicules',
        'vehicle_id': 'ID véhicule',
        'vehicle_type': 'Type',
        'driver': 'Conducteur',
        'license_plate': 'Plaque d\'immatriculation',
        'available': 'Disponible',
        'in_use': 'En utilisation',
        'maintenance': 'Maintenance',
        
        # Alerts
        'weather_alerts': 'Alertes météo',
        'flood': 'Inondation',
        'rain': 'Pluie',
        'wind': 'Vent',
        'heatwave': 'Canicule',
        'severity': 'Gravité',
        'high': 'Élevé',
        'moderate': 'Modéré',
        'low': 'Faible',
        'critical': 'Critique',
        
        # Emergency
        'emergency_dispatch': 'Dispatch d\'urgence',
        'emergency_type': 'Type d\'urgence',
        'location': 'Emplacement',
        'description': 'Description',
        'required_actions': 'Actions requises',
        'send': 'Envoyer',
        
        # Traffic
        'traffic': 'Trafic',
        'traffic_incidents': 'Incidents de trafic',
        'traffic_news': 'Nouvelles du trafic',
        'accident': 'Accident',
        'road_closure': 'Fermeture de route',
        'construction': 'Travaux',
        'congestion': 'Embouteillage',
    },
    'de': {
        # Navigation
        'nav_dashboard': 'Dashboard',
        'nav_equipment': 'Ausrüstung',
        'nav_locations': 'Standorte',
        'nav_location_insights': 'Standort-Erkenntnisse',
        'nav_vehicles': 'Fahrzeuge',
        'nav_maintenance': 'Wartung',
        'nav_weather_alerts': 'Wetterwarnungen',
        'nav_traffic': 'Verkehr',
        'nav_emergency_dispatch': 'Notfall-Disposition',
        'nav_search': 'Suchen',
        
        # Common
        'add': 'Hinzufügen',
        'edit': 'Bearbeiten',
        'delete': 'Löschen',
        'save': 'Speichern',
        'cancel': 'Abbrechen',
        'search': 'Suchen',
        'filter': 'Filter',
        'status': 'Status',
        'actions': 'Aktionen',
        'view': 'Ansehen',
        'back': 'Zurück',
        'close': 'Schließen',
        
        # Dashboard
        'dashboard_title': 'Dashboard',
        'total_equipment': 'Gesamtausrüstung',
        'total_locations': 'Gesamtstandorte',
        'upcoming_maintenance': 'Anstehende Wartung',
        'overdue_maintenance': 'Überfällige Wartung',
        'active_items': 'Aktive Artikel',
        'active_locations': 'Aktive Standorte',
        'next_30_days': 'Nächste 30 Tage',
        'requires_attention': 'Erfordert Aufmerksamkeit',
        
        # Equipment
        'equipment': 'Ausrüstung',
        'equipment_id': 'Ausrüstungs-ID',
        'equipment_name': 'Name',
        'category': 'Kategorie',
        'manufacturer': 'Hersteller',
        'model': 'Modell',
        'serial_number': 'Seriennummer',
        'current_location': 'Aktueller Standort',
        'not_assigned': 'Nicht zugewiesen',
        
        # Vehicles
        'vehicles': 'Fahrzeuge',
        'vehicle_id': 'Fahrzeug-ID',
        'vehicle_type': 'Typ',
        'driver': 'Fahrer',
        'license_plate': 'Kennzeichen',
        'available': 'Verfügbar',
        'in_use': 'In Benutzung',
        'maintenance': 'Wartung',
        
        # Alerts
        'weather_alerts': 'Wetterwarnungen',
        'flood': 'Überschwemmung',
        'rain': 'Regen',
        'wind': 'Wind',
        'heatwave': 'Hitzewelle',
        'severity': 'Schweregrad',
        'high': 'Hoch',
        'moderate': 'Mäßig',
        'low': 'Niedrig',
        'critical': 'Kritisch',
        
        # Emergency
        'emergency_dispatch': 'Notfall-Disposition',
        'emergency_type': 'Notfalltyp',
        'location': 'Standort',
        'description': 'Beschreibung',
        'required_actions': 'Erforderliche Maßnahmen',
        'send': 'Senden',
        
        # Traffic
        'traffic': 'Verkehr',
        'traffic_incidents': 'Verkehrsvorfälle',
        'traffic_news': 'Verkehrsnachrichten',
        'accident': 'Unfall',
        'road_closure': 'Straßensperrung',
        'construction': 'Baustelle',
        'congestion': 'Stau',
    }
}

def get_language():
    """Get current language from session or request"""
    lang = session.get('language', 'en')
    if lang not in TRANSLATIONS:
        lang = 'en'
    return lang

def set_language(lang):
    """Set language in session"""
    if lang in TRANSLATIONS:
        session['language'] = lang
    else:
        session['language'] = 'en'

def translate(key, lang=None):
    """Translate a key to current language"""
    if lang is None:
        lang = get_language()
    
    translations = TRANSLATIONS.get(lang, TRANSLATIONS['en'])
    return translations.get(key, key)

def get_translations(lang=None):
    """Get all translations for a language"""
    if lang is None:
        lang = get_language()
    return TRANSLATIONS.get(lang, TRANSLATIONS['en'])

