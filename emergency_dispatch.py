"""
Emergency Dispatch System for Medical Logistics Platform
Handles emergency notifications via phone and email
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from typing import List, Dict, Optional
import json

class EmergencyDispatch:
    def __init__(self, smtp_server: str = None, smtp_port: int = 587, 
                 email_user: str = None, email_password: str = None):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.email_user = email_user
        self.email_password = email_password
        
        # Default emergency contacts
        self.emergency_contacts = [
            {
                'institution': 'City Hospital',
                'contact_name': 'Emergency Coordinator',
                'phone': '+33-1-2345-6789',
                'email': 'emergency@cityhospital.fr',
                'specialty': 'General Emergency'
            },
            {
                'institution': 'Regional Medical Center',
                'contact_name': 'Dispatch Center',
                'phone': '+33-1-2345-6790',
                'email': 'dispatch@regionalmedical.fr',
                'specialty': 'Trauma Center'
            },
            {
                'institution': 'Ambulance Service',
                'contact_name': 'Fleet Manager',
                'phone': '+33-1-2345-6791',
                'email': 'fleet@ambulance.fr',
                'specialty': 'Medical Transport'
            },
            {
                'institution': 'Fire Department',
                'contact_name': 'Emergency Services',
                'phone': '+33-18',
                'email': 'emergency@firedept.fr',
                'specialty': 'Emergency Response'
            }
        ]
    
    def send_emergency_notification(self, emergency_data: Dict, 
                                   contact_list: List[Dict] = None) -> Dict:
        """
        Send emergency notification to multiple contacts
        
        Args:
            emergency_data: Dictionary with emergency details
            contact_list: List of contacts to notify (uses default if None)
        
        Returns:
            Dictionary with notification results
        """
        contacts = contact_list or self.emergency_contacts
        results = {
            'sent': [],
            'failed': [],
            'timestamp': datetime.now().isoformat()
        }
        
        for contact in contacts:
            try:
                # Send email
                if self.email_user and self.email_password:
                    self._send_email(contact, emergency_data)
                
                # Log phone notification (in production, integrate with SMS/voice API)
                phone_result = self._log_phone_notification(contact, emergency_data)
                
                results['sent'].append({
                    'institution': contact['institution'],
                    'method': 'email',
                    'phone_logged': phone_result
                })
            except Exception as e:
                results['failed'].append({
                    'institution': contact['institution'],
                    'error': str(e)
                })
        
        return results
    
    def _send_email(self, contact: Dict, emergency_data: Dict):
        """Send email notification"""
        if not self.email_user or not self.email_password:
            # Mock email sending
            print(f"[MOCK] Email sent to {contact['email']}: {emergency_data.get('subject', 'Emergency Alert')}")
            return
        
        msg = MIMEMultipart()
        msg['From'] = self.email_user
        msg['To'] = contact['email']
        msg['Subject'] = emergency_data.get('subject', 'Emergency Alert - Medical Logistics Platform')
        
        body = f"""
Emergency Alert Notification

Institution: {contact['institution']}
Contact: {contact['contact_name']}

Emergency Details:
- Type: {emergency_data.get('type', 'Unknown')}
- Severity: {emergency_data.get('severity', 'Unknown')}
- Location: {emergency_data.get('location', 'Unknown')}
- Description: {emergency_data.get('description', 'No description')}
- Timestamp: {emergency_data.get('timestamp', datetime.now().isoformat())}

Required Actions:
{emergency_data.get('actions', 'Please coordinate with our team.')}

Contact Information:
Phone: {contact['phone']}
Email: {contact['email']}

This is an automated message from the Medical Logistics Platform.
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        try:
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email_user, self.email_password)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            raise Exception(f"Email send failed: {str(e)}")
    
    def _log_phone_notification(self, contact: Dict, emergency_data: Dict) -> bool:
        """Log phone notification (mock - in production, integrate with Twilio, etc.)"""
        print(f"[MOCK] Phone notification logged for {contact['phone']}: {emergency_data.get('type', 'Emergency')}")
        return True
    
    def create_emergency_alert(self, alert_type: str, severity: str, 
                              location: str, description: str,
                              actions: str = None) -> Dict:
        """Create emergency alert data structure"""
        return {
            'type': alert_type,
            'severity': severity,
            'location': location,
            'description': description,
            'actions': actions or 'Please coordinate emergency response.',
            'subject': f'EMERGENCY: {alert_type} - {severity.upper()}',
            'timestamp': datetime.now().isoformat()
        }
    
    def get_emergency_contacts(self) -> List[Dict]:
        """Get list of emergency contacts"""
        return self.emergency_contacts
    
    def add_emergency_contact(self, contact: Dict):
        """Add new emergency contact"""
        self.emergency_contacts.append(contact)
    
    def remove_emergency_contact(self, institution: str):
        """Remove emergency contact"""
        self.emergency_contacts = [c for c in self.emergency_contacts 
                                  if c['institution'] != institution]

