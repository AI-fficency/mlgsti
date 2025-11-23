"""
QR Code Generator for Equipment Identification
"""
import qrcode
from PIL import Image, ImageDraw, ImageFont
import os
from typing import Optional

# Try to import styled QR code features (optional)
try:
    from qrcode.image.styledpil import StyledPilImage
    from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
    STYLED_QR_AVAILABLE = True
except ImportError:
    STYLED_QR_AVAILABLE = False

class EquipmentQRGenerator:
    def __init__(self, output_dir: str = "static/qr_codes"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_qr_code(self, equipment_id: str, equipment_name: str, 
                        additional_info: Optional[dict] = None) -> str:
        """
        Generate QR code for equipment
        
        Args:
            equipment_id: Unique equipment identifier
            equipment_name: Name of the equipment
            additional_info: Additional information to encode
        
        Returns:
            Path to generated QR code image
        """
        # Create QR code data
        qr_data = {
            "equipment_id": equipment_id,
            "equipment_name": equipment_name
        }
        
        if additional_info:
            qr_data.update(additional_info)
        
        # Convert to string format
        qr_string = f"EQUIPMENT:{equipment_id}|NAME:{equipment_name}"
        if additional_info:
            for key, value in additional_info.items():
                qr_string += f"|{key.upper()}:{value}"
        
        # Create QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_string)
        qr.make(fit=True)
        
        # Create QR code image (with styling if available)
        if STYLED_QR_AVAILABLE:
            try:
                img = qr.make_image(
                    image_factory=StyledPilImage,
                    module_drawer=RoundedModuleDrawer(),
                    fill_color=(0, 100, 150),  # Medical blue color
                    back_color=(255, 255, 255)
                )
            except:
                # Fallback to simple QR code
                img = qr.make_image(fill_color=(0, 100, 150), back_color=(255, 255, 255))
        else:
            # Simple QR code without styling
            img = qr.make_image(fill_color=(0, 100, 150), back_color=(255, 255, 255))
        
        # Add text label below QR code
        img_width, img_height = img.size
        label_height = 80
        final_img = Image.new('RGB', (img_width, img_height + label_height), 'white')
        final_img.paste(img, (0, 0))
        
        # Draw text
        draw = ImageDraw.Draw(final_img)
        try:
            # Try to use a nice font
            font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
            font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
        except:
            # Fallback to default font
            font_large = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # Draw equipment ID
        text = f"ID: {equipment_id}"
        try:
            bbox = draw.textbbox((0, 0), text, font=font_large)
            text_width = bbox[2] - bbox[0]
        except:
            # Fallback for older PIL versions
            text_width = len(text) * 8  # Approximate width
        text_x = (img_width - text_width) // 2
        draw.text((text_x, img_height + 10), text, fill=(0, 0, 0), font=font_large)
        
        # Draw equipment name
        name_text = equipment_name[:30]  # Truncate if too long
        try:
            bbox = draw.textbbox((0, 0), name_text, font=font_small)
            text_width = bbox[2] - bbox[0]
        except:
            # Fallback for older PIL versions
            text_width = len(name_text) * 6  # Approximate width
        text_x = (img_width - text_width) // 2
        draw.text((text_x, img_height + 35), name_text, fill=(100, 100, 100), font=font_small)
        
        # Save QR code
        filename = f"qr_{equipment_id}.png"
        filepath = os.path.join(self.output_dir, filename)
        final_img.save(filepath, "PNG")
        
        return filepath
    
    def generate_batch_qr_codes(self, equipment_list: list) -> list:
        """Generate QR codes for multiple equipment items"""
        generated_paths = []
        for equipment in equipment_list:
            path = self.generate_qr_code(
                equipment.get('equipment_id'),
                equipment.get('name', ''),
                equipment
            )
            generated_paths.append(path)
        return generated_paths
    
    def decode_qr_data(self, qr_string: str) -> dict:
        """Decode QR code data string"""
        data = {}
        parts = qr_string.split('|')
        for part in parts:
            if ':' in part:
                key, value = part.split(':', 1)
                data[key.lower()] = value
        return data

