"""
Generate PDF Report for Personal AI Fitness Coach Workflow Diagrams
This script creates a professional PDF with all workflow documentation.
"""

import subprocess
import os
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import reportlab
        print("✅ reportlab is installed")
    except ImportError:
        print("❌ reportlab not found. Installing...")
        subprocess.check_call([
            "pip", "install", 
            "reportlab", 
            "weasyprint",  # For HTML to PDF conversion
            "pillow"
        ])
        print("✅ Dependencies installed successfully")

def generate_pdf_from_html():
    """Convert HTML to PDF using weasyprint"""
    try:
        from weasyprint import HTML
        
        html_file = Path("workflow_diagrams.html")
        pdf_file = Path("fitness_coach_workflow_diagrams.pdf")
        
        if not html_file.exists():
            print(f"❌ Error: {html_file} not found!")
            return False
        
        print(f"📄 Converting {html_file} to PDF...")
        HTML(string=open(str(html_file)).read(), base_url='.').write_pdf(str(pdf_file))
        print(f"✅ PDF created successfully: {pdf_file}")
        print(f"📍 Location: {pdf_file.absolute()}")
        return True
        
    except Exception as e:
        print(f"⚠️  Error with weasyprint: {e}")
        return False

def generate_pdf_with_reportlab():
    """Generate PDF using reportlab (fallback method)"""
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
        from reportlab.lib.enums import TA_CENTER, TA_LEFT
        from reportlab.lib import colors
        from datetime import datetime
        
        pdf_file = "fitness_coach_workflow_diagrams.pdf"
        doc = SimpleDocTemplate(pdf_file, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1976D2'),
            spaceAfter=6,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#1976D2'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        # Title
        elements.append(Paragraph("🏋️ Personal AI Fitness Coach", title_style))
        elements.append(Paragraph("Complete Workflow & Architecture Documentation", styles['Normal']))
        elements.append(Spacer(1, 0.3*inch))
        
        # Date
        date_para = ParagraphStyle(
            'DateStyle',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.grey,
            alignment=TA_CENTER
        )
        elements.append(Paragraph(f"Generated on {datetime.now().strftime('%B %d, %Y')}", date_para))
        elements.append(Spacer(1, 0.5*inch))
        
        # Section 1
        elements.append(Paragraph("1. System Workflow Diagram", heading_style))
        desc1 = """This diagram shows the complete flow of the application from user interaction through 
        various processing paths to final output delivery. It includes meal analysis, profile updates, 
        chat queries, and sidebar refresh mechanisms."""
        elements.append(Paragraph(desc1, styles['Normal']))
        elements.append(Spacer(1, 0.2*inch))
        
        key_points_1 = """
        <b>Key Components:</b><br/>
        • Input Processing: Detects meal analysis, chat messages, or profile updates<br/>
        • Meal Analysis Path: Processes photos for nutrition breakdown<br/>
        • Profile Update Path: Extracts and updates user information<br/>
        • Chat Query Path: Retrieves memory context for personalized responses<br/>
        • Sidebar Refresh: Auto-updates profile display on changes
        """
        elements.append(Paragraph(key_points_1, styles['Normal']))
        elements.append(Spacer(1, 0.3*inch))
        elements.append(PageBreak())
        
        # Section 2
        elements.append(Paragraph("2. Data Flow Architecture", heading_style))
        desc2 = """This diagram illustrates how data moves through the system across five distinct layers: 
        Input, Processing, LLM, Storage, and Output. Each layer has specific responsibilities in handling user data."""
        elements.append(Paragraph(desc2, styles['Normal']))
        elements.append(Spacer(1, 0.2*inch))
        
        key_points_2 = """
        <b>Five-Layer Architecture:</b><br/>
        • <b>Input Layer:</b> Streamlit UI captures interactions<br/>
        • <b>Processing Layer:</b> Detection, extraction, memory retrieval<br/>
        • <b>LLM Layer:</b> Ollama with Gemma 2B + embeddings<br/>
        • <b>Storage Layer:</b> JSON files + Chroma vector database<br/>
        • <b>Output Layer:</b> Sidebar, chat, and analysis displays
        """
        elements.append(Paragraph(key_points_2, styles['Normal']))
        elements.append(Spacer(1, 0.3*inch))
        elements.append(PageBreak())
        
        # Section 3
        elements.append(Paragraph("3. Project Implementations", heading_style))
        desc3 = """This project has four different implementations showcasing various architectural patterns:"""
        elements.append(Paragraph(desc3, styles['Normal']))
        elements.append(Spacer(1, 0.2*inch))
        
        key_points_3 = """
        <b>Four Implementations:</b><br/>
        • <b>app.py:</b> Production-ready Streamlit web app ✅<br/>
        • <b>fitness_coach_crew.py:</b> CrewAI multi-agent system<br/>
        • <b>fitness_coach_with_memory.py:</b> Advanced memory system<br/>
        • <b>simple_fitness_coach.py:</b> Basic CLI prototype
        """
        elements.append(Paragraph(key_points_3, styles['Normal']))
        elements.append(Spacer(1, 0.3*inch))
        elements.append(PageBreak())
        
        # Section 4
        elements.append(Paragraph("4. Chat Message Processing", heading_style))
        desc4 = """Step-by-step sequence of processing a user message through the system:"""
        elements.append(Paragraph(desc4, styles['Normal']))
        elements.append(Spacer(1, 0.2*inch))
        
        key_points_4 = """
        <b>Processing Pipeline:</b><br/>
        1. User inputs message via Streamlit<br/>
        2. Message type detector identifies profile update vs. fitness question<br/>
        3. Profile extractor uses regex to parse user information<br/>
        4. Memory retriever performs similarity search (k=3) in vector DB<br/>
        5. LLM generates response with full context<br/>
        6. Response saved to memory every 5 messages<br/>
        7. UI displays response and updates chat history
        """
        elements.append(Paragraph(key_points_4, styles['Normal']))
        elements.append(Spacer(1, 0.3*inch))
        elements.append(PageBreak())
        
        # Section 5: Technology Stack
        elements.append(Paragraph("5. Technology Stack", heading_style))
        
        tech_data = [
            ["Component", "Technology", "Purpose"],
            ["Frontend", "Streamlit", "Interactive Web UI"],
            ["LLM Engine", "Ollama + Gemma 2B", "Local Language Model"],
            ["LLM Framework", "LangChain", "LLM Abstraction & Memory"],
            ["Agent Framework", "CrewAI", "Multi-Agent Orchestration"],
            ["Vector Database", "Chroma", "Semantic Search & Memory"],
            ["Embeddings", "Ollama Embeddings", "Text-to-Vector Conversion"],
            ["Data Persistence", "JSON", "User Profiles & Progress"],
            ["Session Management", "Streamlit State", "In-Memory Chat History"],
        ]
        
        t = Table(tech_data)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1976D2')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')])
        ]))
        
        elements.append(t)
        elements.append(Spacer(1, 0.3*inch))
        elements.append(PageBreak())
        
        # Key Insights
        elements.append(Paragraph("Key Insights", heading_style))
        
        insights = """
        <b>✅ Local-First Architecture:</b> Everything runs locally with no cloud dependencies<br/><br/>
        <b>✅ Cost-Effective:</b> Uses open-source Gemma 2B - eliminates API costs<br/><br/>
        <b>✅ Semantic Memory:</b> Vector database provides intelligent context retrieval<br/><br/>
        <b>✅ Modular Design:</b> Multiple implementations showcase different patterns<br/><br/>
        <b>✅ Production-Ready:</b> Persistent state, error handling, user-friendly UI<br/><br/>
        <b>✅ Scalable Pattern:</b> Agent-based architecture allows adding new specialist roles<br/><br/>
        <b>✅ Privacy-First:</b> All user data stays on-device, no external APIs required<br/><br/>
        <b>✅ Real-Time Feedback:</b> Instant response generation with timing metrics
        """
        elements.append(Paragraph(insights, styles['Normal']))
        
        # Build PDF
        doc.build(elements)
        print(f"✅ PDF created successfully: {pdf_file}")
        print(f"📍 Location: {os.path.abspath(pdf_file)}")
        return True
        
    except Exception as e:
        print(f"❌ Error creating PDF with reportlab: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("🏋️  Personal AI Fitness Coach - PDF Report Generator")
    print("="*60 + "\n")
    
    # Check dependencies
    check_dependencies()
    print()
    
    # Try to generate PDF
    print("📄 Generating PDF report...\n")
    
    # First try weasyprint (better for HTML to PDF)
    try:
        from weasyprint import HTML
        if generate_pdf_from_html():
            print("\n✅ PDF generation completed successfully!")
            return
    except ImportError:
        pass
    
    # Fallback to reportlab
    if generate_pdf_with_reportlab():
        print("\n✅ PDF generation completed successfully!")
        return
    
    print("\n❌ PDF generation failed. Please check the errors above.")
    print("\n💡 Alternative: You can manually convert the HTML file:")
    print("   1. Open workflow_diagrams.html in your browser")
    print("   2. Press Ctrl+P (Windows) or Cmd+P (Mac)")
    print("   3. Click 'Print to PDF'")

if __name__ == "__main__":
    main()
