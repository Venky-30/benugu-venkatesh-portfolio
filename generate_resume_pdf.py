import os
import sys
import subprocess

# Ensure reportlab is installed
try:
    import reportlab
except ImportError:
    print("Installing reportlab...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "reportlab"])
    import reportlab

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            super().showPage()
        super().save()

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#6B7280"))
        
        # Draw top header rule and title
        self.setStrokeColor(colors.HexColor("#E5E7EB"))
        self.setLineWidth(0.5)
        
        # Don't draw header/footer rules on first page if desired, but for a 2-page resume it's fine
        if self._pageNumber > 1:
            self.line(54, 750, 558, 750)
            self.drawString(54, 755, "Benugu Venkatesh — Resume")
            
        # Draw bottom footer
        self.line(54, 45, 558, 45)
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(558, 32, page_text)
        self.drawString(54, 32, "Confidential · Kakinada, Andhra Pradesh, India")
        self.restoreState()

def build_pdf(filename="Benugu_Venkatesh_Resume.pdf"):
    # Margins: 0.5 inches (36pt) or 0.75 inches (54pt)
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=40,
        rightMargin=40,
        topMargin=45,
        bottomMargin=55
    )

    styles = getSampleStyleSheet()
    
    # Define custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor("#111827"),
        alignment=1, # Center
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#4B5563"),
        alignment=1, # Center
        spaceAfter=4
    )
    
    tagline_style = ParagraphStyle(
        'DocTagline',
        parent=styles['Normal'],
        fontName='Helvetica-BoldOblique',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#0D9488"), # Teal accent
        alignment=1, # Center
        spaceAfter=12
    )

    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=14,
        textColor=colors.HexColor("#1F2937"),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#374151")
    )
    
    bold_body_style = ParagraphStyle(
        'BoldBody',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    bullet_style = ParagraphStyle(
        'BulletText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#374151"),
        leftIndent=12,
        firstLineIndent=-10,
        spaceBefore=2,
        spaceAfter=2
    )

    job_title_style = ParagraphStyle(
        'JobTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=colors.HexColor("#111827")
    )

    job_org_style = ParagraphStyle(
        'JobOrg',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=colors.HexColor("#0F766E"), # Dark Teal
        alignment=2 # Right alignment
    )

    job_date_style = ParagraphStyle(
        'JobDate',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=11,
        textColor=colors.HexColor("#6B7280"),
        alignment=2 # Right alignment
    )

    story = []

    # --- Header Block ---
    story.append(Paragraph("Benugu Venkatesh", title_style))
    story.append(Paragraph(
        "Kakinada, Andhra Pradesh, India &nbsp;|&nbsp; "
        "<a href='mailto:benuguvenkatesh75@gmail.com'><font color='#0D9488'>benuguvenkatesh75@gmail.com</font></a> &nbsp;|&nbsp; "
        "<a href='https://www.linkedin.com/in/benugu-venkatesh-109347381/'><font color='#0D9488'>linkedin.com/in/benugu-venkatesh-109347381</font></a>",
        subtitle_style
    ))
    story.append(Paragraph("Aspiring Data Analyst | Python · MySQL · C · JavaScript · HTML & CSS", tagline_style))
    
    def add_section_divider(title):
        # Section title and divider line
        divider_data = [
            [Paragraph(title, section_heading), '']
        ]
        t = Table(divider_data, colWidths=[120, 412])
        t.setStyle(TableStyle([
            ('LINEBELOW', (0,0), (-1,-1), 1.5, colors.HexColor("#0D9488")),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('TOPPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(t)
        story.append(Spacer(1, 4))

    # --- Professional Summary ---
    add_section_divider("PROFESSIONAL SUMMARY")
    summary_text = (
        "Motivated Computer Science undergraduate with hands-on experience in data analytics, "
        "generative AI, and database management. Completed multiple industry-recognized job "
        "simulations with Deloitte and Tata, demonstrating the ability to derive insights from "
        "complex datasets. Proficient in Python, MySQL, and prompt engineering, with a strong "
        "foundation in cloud-based AI services through AWS. Seeking an entry-level data analyst "
        "or software developer role to apply analytical and technical skills in a professional environment."
    )
    story.append(Paragraph(summary_text, body_style))
    story.append(Spacer(1, 8))

    # --- Education ---
    add_section_divider("EDUCATION")
    edu_table_data = [
        [Paragraph("Pydah College of Engineering", job_title_style), Paragraph("Kakinada, Andhra Pradesh, India", job_date_style)],
        [Paragraph("Bachelor of Technology – Computer Science and Engineering", ParagraphStyle('EduSpec', parent=body_style, fontName='Helvetica-Oblique')), Paragraph("Sep 2023 – Sep 2028", job_date_style)]
    ]
    edu_table = Table(edu_table_data, colWidths=[380, 152])
    edu_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
        ('TOPPADDING', (0,0), (-1,-1), 1),
    ]))
    story.append(edu_table)
    story.append(Paragraph("• Relevant Coursework: Data Structures, Database Management Systems (DBMS), Operating Systems, Web Technologies, Programming in C & Python", bullet_style))
    story.append(Paragraph("• Actively pursuing certifications in Data Analytics and Generative AI alongside academic curriculum", bullet_style))
    story.append(Spacer(1, 8))

    # --- Technical Skills ---
    add_section_divider("TECHNICAL SKILLS")
    skills_data = [
        [Paragraph("Programming Languages:", bold_body_style), Paragraph("Python, C, JavaScript", body_style)],
        [Paragraph("Web Technologies:", bold_body_style), Paragraph("HTML5, CSS3", body_style)],
        [Paragraph("Databases:", bold_body_style), Paragraph("MySQL, SQL (Querying, Joins, Aggregations, Schema Design)", body_style)],
        [Paragraph("Data & Analytics:", bold_body_style), Paragraph("Data Analysis, Data Visualization, Spreadsheet Modeling, Statistical Reasoning", body_style)],
        [Paragraph("AI / Cloud:", bold_body_style), Paragraph("Prompt Engineering, Generative AI Concepts, AWS Generative AI Foundations", body_style)],
        [Paragraph("Tools & Platforms:", bold_body_style), Paragraph("Git, VS Code, Jupyter Notebook, Microsoft Excel", body_style)],
        [Paragraph("Soft Skills:", bold_body_style), Paragraph("Analytical Thinking, Problem Solving, Attention to Detail, Self-Directed Learning", body_style)]
    ]
    skills_table = Table(skills_data, colWidths=[140, 392])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(skills_table)
    story.append(Spacer(1, 8))

    # --- Projects ---
    add_section_divider("PROJECTS")
    
    # Project 1
    proj1_table_data = [
        [Paragraph("Data-Driven Insights Dashboard", job_title_style), Paragraph("2024", job_date_style)],
        [Paragraph("Python, Pandas, Matplotlib", ParagraphStyle('ProjTech', parent=body_style, fontName='Helvetica-Oblique', textColor=colors.HexColor("#4B5563"))), ""]
    ]
    proj1_table = Table(proj1_table_data, colWidths=[400, 132])
    proj1_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
        ('TOPPADDING', (0,0), (-1,-1), 1),
    ]))
    story.append(proj1_table)
    story.append(Paragraph("• Designed and built a data pipeline to clean, transform, and visualize a 1,000+ row dataset, reducing manual analysis time by approximately 40%.", bullet_style))
    story.append(Paragraph("• Applied data wrangling techniques using Pandas to handle missing values and outliers, ensuring 95%+ data accuracy before visualization.", bullet_style))
    story.append(Paragraph("• Produced 5+ interactive charts using Matplotlib to communicate key business trends to a non-technical audience.", bullet_style))
    story.append(Spacer(1, 6))

    # Project 2
    proj2_table_data = [
        [Paragraph("Student Database Management System", job_title_style), Paragraph("2024", job_date_style)],
        [Paragraph("MySQL, Python", ParagraphStyle('ProjTech2', parent=body_style, fontName='Helvetica-Oblique', textColor=colors.HexColor("#4B5563"))), ""]
    ]
    proj2_table = Table(proj2_table_data, colWidths=[400, 132])
    proj2_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
        ('TOPPADDING', (0,0), (-1,-1), 1),
    ]))
    story.append(proj2_table)
    story.append(Paragraph("• Architected a normalized relational database schema with 4+ tables to manage student records, grades, and course enrollment for a simulated 200-student institution.", bullet_style))
    story.append(Paragraph("• Implemented 15+ complex SQL queries including complex JOINs, subqueries, and aggregate functions to generate academic performance reports.", bullet_style))
    story.append(Paragraph("• Reduced data retrieval time by optimizing indexed queries, improving query performance by an estimated 30%.", bullet_style))
    story.append(Spacer(1, 6))

    # Project 3
    proj3_table_data = [
        [Paragraph("Responsive Portfolio Website", job_title_style), Paragraph("2023", job_date_style)],
        [Paragraph("HTML5, CSS3, JavaScript", ParagraphStyle('ProjTech3', parent=body_style, fontName='Helvetica-Oblique', textColor=colors.HexColor("#4B5563"))), ""]
    ]
    proj3_table = Table(proj3_table_data, colWidths=[400, 132])
    proj3_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
        ('TOPPADDING', (0,0), (-1,-1), 1),
    ]))
    story.append(proj3_table)
    story.append(Paragraph("• Developed and deployed a fully responsive personal portfolio website showcasing projects and skills, achieving cross-browser compatibility across 3+ major browsers.", bullet_style))
    story.append(Paragraph("• Implemented interactive UI components using vanilla JavaScript, improving user engagement and demonstrating front-end development competency.", bullet_style))
    story.append(Spacer(1, 8))

    # --- Certifications & Job Simulations ---
    add_section_divider("CERTIFICATIONS & JOB SIMULATIONS")
    
    cert_items = [
        ("Deloitte Australia – Data Analytics Job Simulation", "Forage, 2025", 
         "Analyzed business datasets and created data visualizations to support data-driven decision-making, simulating real-world analyst responsibilities at a Big 4 firm."),
        ("Tata – GenAI Powered Data Analytics Job Simulation", "Forage, 2025", 
         "Leveraged generative AI tools to accelerate data analysis workflows, producing actionable insights from structured business data in a simulated enterprise environment."),
        ("AWS Academy Graduate – Generative AI Foundations", "Amazon Web Services, 2025", 
         "Completed AWS-accredited training covering foundational concepts of large language models, prompt engineering, and cloud-based AI service deployment."),
        ("AI Skills Fest 2026", "Microsoft, 2026", 
         "Participated in Microsoft's global AI upskilling event, gaining practical knowledge of applied AI tools and responsible AI development practices.")
    ]
    
    for title, org, desc in cert_items:
        cert_table_data = [
            [Paragraph(title, job_title_style), Paragraph(org, job_date_style)]
        ]
        cert_table = Table(cert_table_data, colWidths=[380, 152])
        cert_table.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 1),
            ('TOPPADDING', (0,0), (-1,-1), 1),
        ]))
        story.append(cert_table)
        story.append(Paragraph(f"• {desc}", bullet_style))
        story.append(Spacer(1, 4))
        
    story.append(Spacer(1, 4))

    # --- Achievements & Activities ---
    add_section_divider("ACHIEVEMENTS & ACTIVITIES")
    story.append(Paragraph("• Completed 4 industry-recognized virtual job simulations across data analytics and AI domains through Forage, demonstrating proactive professional development.", bullet_style))
    story.append(Paragraph("• Self-studied AWS Generative AI Foundations and earned a verified training badge, expanding cloud AI competency beyond standard coursework.", bullet_style))
    story.append(Paragraph("• Consistently pursued additional certifications alongside a 5-year B.Tech program, reflecting strong initiative and time management skills.", bullet_style))

    # Build the document using SimpleDocTemplate and NumberedCanvas
    doc.build(story, canvasmaker=NumberedCanvas)

if __name__ == "__main__":
    build_pdf()
    print("Resume PDF generated successfully!")
