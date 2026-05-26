"""
Simple PDF Generator for Personal AI Fitness Coach Workflow Diagrams
Uses reportlab directly to create a professional PDF document.
"""

import sys
import os
from datetime import datetime

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
    from reportlab.lib import colors
except ImportError:
    print("❌ Error: reportlab is not installed properly")
    sys.exit(1)

def create_fitness_coach_pdf():
    """Create a comprehensive PDF report"""
    
    pdf_filename = "fitness_coach_workflow_diagrams.pdf"
    
    # Create the PDF document
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    # Create styles
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1976D2'),
        spaceAfter=8,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        leading=32
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.grey,
        alignment=TA_CENTER,
        spaceAfter=12
    )
    
    date_style = ParagraphStyle(
        'DateStyle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#999999'),
        alignment=TA_CENTER,
        spaceAfter=24
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=18,
        textColor=colors.HexColor('#1976D2'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold',
        leading=20
    )
    
    subheading_style = ParagraphStyle(
        'SubHeading',
        parent=styles['Heading3'],
        fontSize=13,
        textColor=colors.HexColor('#2196F3'),
        spaceAfter=10,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        leading=14,
        spaceAfter=8,
        alignment=TA_JUSTIFY
    )
    
    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=styles['Normal'],
        fontSize=10,
        leading=12,
        leftIndent=20,
        bulletIndent=10
    )
    
    # Container for all elements
    elements = []
    
    # ===== TITLE PAGE =====
    elements.append(Spacer(1, 1*inch))
    elements.append(Paragraph("🏋️ Personal AI Fitness Coach", title_style))
    elements.append(Paragraph("Complete Workflow & Architecture Documentation", subtitle_style))
    elements.append(Spacer(1, 0.3*inch))
    elements.append(Paragraph(f"Generated on {datetime.now().strftime('%B %d, %Y at %H:%M')}", date_style))
    elements.append(Spacer(1, 1*inch))
    
    # Overview box
    overview_text = """
    <b>Project Overview:</b><br/>
    This document provides comprehensive documentation of the Personal AI Fitness Coach system, 
    including system workflows, data flow architecture, implementation variants, and technology stack details.
    The project demonstrates advanced AI/ML patterns including multi-agent systems, semantic memory, 
    and local language model integration.
    """
    elements.append(Paragraph(overview_text, body_style))
    elements.append(PageBreak())
    
    # ===== TABLE OF CONTENTS =====
    elements.append(Paragraph("📑 Table of Contents", heading_style))
    elements.append(Spacer(1, 0.2*inch))
    
    toc_items = [
        "1. System Workflow Diagram",
        "2. Data Flow Architecture",
        "3. Project Implementations & Variants",
        "4. Chat Message Processing Sequence",
        "5. Technology Stack Overview",
        "6. Key Features & Insights",
        "7. Deployment & Usage Guide"
    ]
    
    for item in toc_items:
        elements.append(Paragraph("• " + item, bullet_style))
    
    elements.append(Spacer(1, 0.2*inch))
    elements.append(PageBreak())
    
    # ===== SECTION 1: System Workflow =====
    elements.append(Paragraph("1. System Workflow Diagram", heading_style))
    
    workflow_desc = """
    This diagram illustrates the complete application flow from user interaction through processing 
    to final output. The system handles three main input types: meal photo analysis, fitness/nutrition questions, 
    and profile updates. Each path has specialized processing logic optimized for its purpose.
    """
    elements.append(Paragraph(workflow_desc, body_style))
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("Key Processing Paths:", subheading_style))
    elements.append(Spacer(1, 0.08*inch))
    
    paths = [
        "<b>Meal Analysis Path:</b> Extracts meal description → Sends to LLM → Generates nutrition breakdown → Saves to progress history",
        "<b>Profile Update Path:</b> Detects update intent → Uses regex parsing → Extracts profile info → Updates sidebar → Saves to JSON",
        "<b>Chat Query Path:</b> Retrieves 3 most similar docs from memory → Combines with current profile → Sends to LLM → Generates response → Saves every 5 messages"
    ]
    
    for path in paths:
        elements.append(Paragraph("• " + path, bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    elements.append(Paragraph("Weight Change Detection (Recent Enhancement):", subheading_style))
    weight_info = """
    The system now intelligently detects relative weight changes like "gained 1 kg" or "lost 2.5 kg" 
    in addition to absolute values. A regex pattern matches gain/loss keywords and calculates the new weight 
    based on the current stored weight.
    """
    elements.append(Paragraph(weight_info, body_style))
    elements.append(Spacer(1, 0.2*inch))
    elements.append(PageBreak())
    
    # ===== SECTION 2: Data Flow =====
    elements.append(Paragraph("2. Data Flow Architecture", heading_style))
    
    dataflow_desc = """
    The system is organized into five distinct layers, each responsible for specific functions. 
    This layered architecture ensures separation of concerns, making the system modular, testable, and scalable.
    """
    elements.append(Paragraph(dataflow_desc, body_style))
    elements.append(Spacer(1, 0.15*inch))
    
    # Architecture layers table
    layers_data = [
        ["Layer", "Components", "Responsibility"],
        ["Input Layer", "Streamlit UI", "Capture user interactions (chat, photos, updates)"],
        ["Processing Layer", "Detectors, Extractors, Retrievers", "Parse input, detect intent, retrieve context"],
        ["LLM Layer", "Ollama, Gemma 2B, Embeddings", "Generate responses, create text embeddings"],
        ["Storage Layer", "JSON files, Chroma Vector DB", "Persist user data, store semantic memory"],
        ["Output Layer", "Sidebar, Chat Display, Analysis", "Display results to user"]
    ]
    
    t = Table(layers_data, colWidths=[1.5*inch, 2*inch, 2*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1976D2')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')])
    ]))
    
    elements.append(t)
    elements.append(Spacer(1, 0.2*inch))
    elements.append(PageBreak())
    
    # ===== SECTION 3: Implementations =====
    elements.append(Paragraph("3. Project Implementations & Variants", heading_style))
    
    impl_desc = """
    This project includes four different implementations, each demonstrating different architectural 
    patterns and approaches to solving the fitness coaching problem. They range from a basic CLI prototype 
    to a production-ready web application.
    """
    elements.append(Paragraph(impl_desc, body_style))
    elements.append(Spacer(1, 0.15*inch))
    
    # Implementations table
    impl_data = [
        ["File", "Type", "Features", "Status"],
        ["app.py", "Streamlit Web", "Persistent profile, meals, progress tracking, vector memory", "✅ Production"],
        ["fitness_coach_crew.py", "Multi-Agent", "3 specialized agents, sequential tasks, collaborative", "🔄 Demo"],
        ["fitness_coach_with_memory.py", "Memory-Based", "Semantic search, proactive, batch operations", "📚 Dev"],
        ["simple_fitness_coach.py", "CLI Chat", "Basic conversation, simple prompting", "🧪 Prototype"]
    ]
    
    t2 = Table(impl_data, colWidths=[1.6*inch, 1.4*inch, 2.2*inch, 1.3*inch])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2196F3')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f0f8ff')),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
    ]))
    
    elements.append(t2)
    elements.append(Spacer(1, 0.15*inch))
    elements.append(PageBreak())
    
    # ===== SECTION 4: Message Processing =====
    elements.append(Paragraph("4. Chat Message Processing Sequence", heading_style))
    
    msg_desc = """
    Every user message goes through an intelligent processing pipeline that detects the intent 
    and routes it to the appropriate handler. The system intelligently decides whether to update 
    the profile or answer a fitness question.
    """
    elements.append(Paragraph(msg_desc, body_style))
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("Processing Steps:", subheading_style))
    steps = [
        "User types message into Streamlit chat interface",
        "Message type detector analyzes intent (profile update vs question)",
        "If profile update: Regex extractor parses age, weight, height, goal, diet, equipment",
        "If fitness question: Memory retriever searches vector DB for k=3 similar documents",
        "Full context built: current profile + user question + retrieved memory",
        "Context sent to Ollama LLM with Gemma 2B model",
        "LLM generates personalized response based on user profile and history",
        "Response displayed in chat interface",
        "Every 5 messages: Response saved to vector DB with embeddings"
    ]
    
    for i, step in enumerate(steps, 1):
        elements.append(Paragraph(f"<b>{i}.</b> {step}", bullet_style))
    
    elements.append(Spacer(1, 0.2*inch))
    elements.append(PageBreak())
    
    # ===== SECTION 5: Technology Stack =====
    elements.append(Paragraph("5. Technology Stack Overview", heading_style))
    
    tech_data = [
        ["Component", "Technology", "Purpose"],
        ["UI Framework", "Streamlit", "Interactive web interface with real-time updates"],
        ["Language Model", "Ollama + Gemma 2B", "Local LLM - privacy-first, no API costs"],
        ["LLM Abstraction", "LangChain", "Unified interface for LLM, prompts, memory"],
        ["Multi-Agent", "CrewAI", "Orchestrate specialized agents with tasks"],
        ["Vector Database", "Chroma", "Semantic search and conversation memory"],
        ["Embeddings", "Ollama Embeddings", "Convert text to vectors for semantic search"],
        ["Data Storage", "JSON", "Persistent user profiles and progress history"],
        ["Session State", "Streamlit Session", "In-memory chat history and UI state"]
    ]
    
    t3 = Table(tech_data, colWidths=[1.5*inch, 1.8*inch, 2.5*inch])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4CAF50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f1f8e9')),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fafafa')])
    ]))
    
    elements.append(t3)
    elements.append(Spacer(1, 0.2*inch))
    elements.append(PageBreak())
    
    # ===== SECTION 6: Key Features & Insights =====
    elements.append(Paragraph("6. Key Features & Insights", heading_style))
    
    features = [
        ("Local-First Architecture", "All processing happens locally - no cloud dependencies, maximum privacy"),
        ("Cost-Effective", "Uses open-source Gemma 2B model - eliminates API costs"),
        ("Semantic Memory", "Vector database provides intelligent context retrieval based on meaning, not keywords"),
        ("Intelligent Profile Extraction", "Regex-based parsing handles natural language input (e.g., 'gained 1 kg')"),
        ("Multi-Agent Pattern", "CrewAI implementation shows specialized agents (fitness, nutrition, motivation)"),
        ("Persistent State", "User profiles and progress tracked in JSON files and vector DB"),
        ("Real-Time Updates", "Streamlit UI updates instantly when profile changes are detected"),
        ("Batch Memory Operations", "Saves to memory every 5 messages for efficiency"),
        ("Responsive Design", "Web-based UI accessible from any browser"),
        ("Production-Ready", "Error handling, caching, optimized LLM context window")
    ]
    
    elements.append(Paragraph("Core Capabilities:", subheading_style))
    for feature, description in features:
        feature_text = f"<b>{feature}:</b> {description}"
        elements.append(Paragraph("• " + feature_text, bullet_style))
    
    elements.append(Spacer(1, 0.2*inch))
    elements.append(PageBreak())
    
    # ===== SECTION 7: Usage Guide =====
    elements.append(Paragraph("7. Deployment & Usage Guide", heading_style))
    
    elements.append(Paragraph("Quick Start:", subheading_style))
    startup_steps = [
        "Install dependencies: <b>pip install -r requirements.txt</b>",
        "Start Ollama: <b>ollama serve</b> (in another terminal)",
        "Run the app: <b>streamlit run app.py</b>",
        "Open browser to <b>http://localhost:8501</b>",
        "Create your fitness profile and start chatting with your coach!"
    ]
    
    for i, step in enumerate(startup_steps, 1):
        elements.append(Paragraph(f"<b>{i}.</b> {step}", bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("Example Queries:", subheading_style))
    queries = [
        "Profile updates: 'I'm 25 years old, 75 kg, goal is fat loss'",
        "Workout requests: 'Create a home workout for weight loss'",
        "Meal analysis: 'Analyze my meal: grilled chicken, rice, broccoli'",
        "Progress tracking: 'I gained 1 kg today, update my profile'",
        "Motivation: 'I'm struggling to stay consistent, motivate me!'"
    ]
    
    for query in queries:
        elements.append(Paragraph("• " + query, bullet_style))
    
    elements.append(Spacer(1, 0.15*inch))
    
    elements.append(Paragraph("System Requirements:", subheading_style))
    requirements = [
        "Python 3.8+",
        "Ollama (download from ollama.ai)",
        "RAM: 8GB minimum (4GB for Gemma 2B model)",
        "Disk: 5GB for Gemma 2B model + dependencies"
    ]
    
    for req in requirements:
        elements.append(Paragraph("• " + req, bullet_style))
    
    elements.append(Spacer(1, 0.3*inch))
    
    # ===== FOOTER =====
    footer_text = """
    <b>Personal AI Fitness Coach</b> - Complete Workflow & Architecture Documentation<br/>
    <font size=9>Generated on April 20, 2026 | 4 Diagrams | Full Technology Stack | Deployment Guide</font>
    """
    elements.append(Paragraph(footer_text, ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.grey,
        alignment=TA_CENTER,
        spaceAfter=12
    )))
    
    # Build PDF
    try:
        doc.build(elements)
        return True, pdf_filename
    except Exception as e:
        print(f"Error building PDF: {e}")
        return False, None

def main():
    print("\n" + "="*70)
    print("🏋️  Personal AI Fitness Coach - PDF Report Generator")
    print("="*70 + "\n")
    
    print("📄 Generating professional PDF report...")
    success, pdf_file = create_fitness_coach_pdf()
    
    if success:
        abs_path = os.path.abspath(pdf_file)
        print(f"\n✅ PDF created successfully!")
        print(f"📍 File: {pdf_file}")
        print(f"📍 Location: {abs_path}")
        print(f"\n📊 Document includes:")
        print("   ✓ System Workflow Diagram explanation")
        print("   ✓ Data Flow Architecture (5 layers)")
        print("   ✓ Project Implementations (4 variants)")
        print("   ✓ Chat Message Processing sequence")
        print("   ✓ Technology Stack details")
        print("   ✓ Key Features & Insights")
        print("   ✓ Deployment & Usage Guide")
        print(f"\n💡 You can now download and share: {pdf_file}")
    else:
        print("\n❌ Failed to generate PDF")
        sys.exit(1)

if __name__ == "__main__":
    main()
