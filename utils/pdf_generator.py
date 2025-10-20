from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.colors import HexColor
import os

def generate_pdf_resume(user_data, resume_content, output_path):
    try:
        doc = SimpleDocTemplate(output_path, pagesize=letter,
                                rightMargin=0.75*inch, leftMargin=0.75*inch,
                                topMargin=0.75*inch, bottomMargin=0.75*inch)
        
        styles = getSampleStyleSheet()
        
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=HexColor('#1a1a1a'),
            spaceAfter=6,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=HexColor('#2c3e50'),
            spaceAfter=8,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['BodyText'],
            fontSize=10,
            textColor=HexColor('#333333'),
            spaceAfter=6,
            alignment=TA_LEFT,
            fontName='Helvetica'
        )
        
        story = []
        
        name = user_data.get('name', 'Resume')
        story.append(Paragraph(name.upper(), title_style))
        story.append(Spacer(1, 0.1*inch))
        
        contact_info = f"{user_data.get('phone', '')} | {user_data.get('location', '')}"
        story.append(Paragraph(contact_info, body_style))
        story.append(Spacer(1, 0.2*inch))
        
        lines = resume_content.split('\n')
        current_section = None
        
        for line in lines:
            line = line.strip()
            if not line:
                story.append(Spacer(1, 0.1*inch))
                continue
            
            if line.isupper() or line.endswith(':'):
                story.append(Paragraph(line, heading_style))
            else:
                story.append(Paragraph(line, body_style))
        
        doc.build(story)
        return True
    
    except Exception as e:
        print(f"Error generating PDF: {e}")
        return False
