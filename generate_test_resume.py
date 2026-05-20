import os
import sys
import subprocess

# 1. Self-installation block for ReportLab if missing
try:
    import reportlab
except ImportError:
    print("ReportLab is not installed. Installing it automatically via pip...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "reportlab"])
        import reportlab
        print("ReportLab successfully installed!")
    except Exception as e:
        print(f"Error: Failed to install reportlab programmatically. Please install it manually with: pip install reportlab. Error detail: {str(e)}")
        sys.exit(1)

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_pdf(filename="sample_resume.pdf"):
    """
    Generates a high-quality professional test resume in PDF format
    using reportlab flowables. Contains real-world target skills.
    """
    # Create the document template
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    story = []
    
    # Pre-configure styles
    styles = getSampleStyleSheet()
    
    # Custom colors matching the futuristic ResumeIQ aesthetics slightly or keeping standard corporate layout
    primary_color = colors.HexColor("#0f172a") # Slate 900
    secondary_color = colors.HexColor("#4f46e5") # Indigo 600
    text_color = colors.HexColor("#334155") # Slate 700
    
    # Header styles
    name_style = ParagraphStyle(
        'HeaderName',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=primary_color,
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'HeaderSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=14,
        textColor=secondary_color,
        spaceAfter=6
    )
    
    contact_style = ParagraphStyle(
        'HeaderContact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=11,
        textColor=text_color,
        spaceAfter=15
    )
    
    # Section Heading styles
    section_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=15,
        textColor=primary_color,
        spaceBefore=12,
        spaceAfter=4,
        keepWithNext=True
    )
    
    # Body text styles
    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=text_color,
        spaceAfter=6
    )
    
    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=text_color,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )
    
    # Skills grid styling
    skill_title_style = ParagraphStyle(
        'SkillTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        textColor=primary_color
    )
    
    skill_list_style = ParagraphStyle(
        'SkillList',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=12,
        textColor=text_color
    )

    # --- HEADER SECTION ---
    story.append(Paragraph("JOHN DOE", name_style))
    story.append(Paragraph("SENIOR FULL-STACK SOFTWARE ENGINEER", subtitle_style))
    story.append(Paragraph("Email: john.doe@email.dev | Phone: +1 (555) 019-2834 | GitHub: github.com/johndoe | LinkedIn: linkedin.com/in/johndoe", contact_style))
    
    # Horizontal line below header
    d_table = Table([[""]], colWidths=[540], rowHeights=[2])
    d_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), secondary_color),
        ('PADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(d_table)
    story.append(Spacer(1, 10))

    # --- SUMMARY SECTION ---
    story.append(Paragraph("PROFESSIONAL SUMMARY", section_style))
    summary_text = (
        "Innovative and results-driven Senior Full-Stack Engineer with 6+ years of experience "
        "architecting and deploying highly scalable web applications. Expert in modern Python backends "
        "and modular React micro-frontends. Passionate about automating containerized workflows and "
        "optimizing cloud-native deployment pipelines."
    )
    story.append(Paragraph(summary_text, body_style))
    story.append(Spacer(1, 6))

    # --- TECHNICAL SKILLS SECTION ---
    # We will display these in an elegant, structured 2-column key-value grid using reportlab Tables.
    # This ensures exact parsing of our 150+ skills database matches.
    story.append(Paragraph("CORE TECHNICAL SKILLS", section_style))
    
    skills_data = [
        [Paragraph("Programming Languages:", skill_title_style), Paragraph("Python, TypeScript, JavaScript, SQL, Bash", skill_list_style)],
        [Paragraph("Frontend Frameworks:", skill_title_style), Paragraph("React, Redux, Next.js, HTML5, CSS3, Tailwind CSS", skill_list_style)],
        [Paragraph("Backend & APIs:", skill_title_style), Paragraph("FastAPI, Django, REST APIs, GraphQL, WebSockets", skill_list_style)],
        [Paragraph("Databases & Cache:", skill_title_style), Paragraph("PostgreSQL, Redis, SQLite, MongoDB", skill_list_style)],
        [Paragraph("Cloud & DevOps:", skill_title_style), Paragraph("Docker, AWS (EC2, S3, Lambda), Git, GitHub Actions, Nginx", skill_list_style)]
    ]
    
    skills_table = Table(skills_data, colWidths=[140, 400])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(skills_table)
    story.append(Spacer(1, 10))

    # --- PROFESSIONAL EXPERIENCE SECTION ---
    story.append(Paragraph("PROFESSIONAL EXPERIENCE", section_style))
    
    # Job 1
    story.append(Paragraph("<b>Lead Software Engineer</b> | CloudScale Tech Solutions (2022 – Present)", body_style))
    story.append(Paragraph("• Architected a modular microservices platform using <b>FastAPI</b>, <b>Docker</b>, and <b>PostgreSQL</b>, reducing latency by 45%.", bullet_style))
    story.append(Paragraph("• Engineered frontend responsive dashboard interfaces using <b>React</b>, <b>Redux</b>, and <b>Tailwind CSS</b> for 100k+ active weekly users.", bullet_style))
    story.append(Paragraph("• Set up robust CI/CD pipelines via <b>GitHub Actions</b> to automate container builds and continuous deployments to <b>AWS</b> ECS.", bullet_style))
    story.append(Spacer(1, 5))
    
    # Job 2
    story.append(Paragraph("<b>Full-Stack Developer</b> | DeltaWeb Systems Inc. (2020 – 2022)", body_style))
    story.append(Paragraph("• Constructed enterprise data-analytics applications utilizing <b>Django</b>, <b>REST APIs</b>, and <b>MongoDB</b> databases.", bullet_style))
    story.append(Paragraph("• Implemented efficient server-side caching using <b>Redis</b>, cutting database query bottlenecks by 60%.", bullet_style))
    story.append(Paragraph("• Maintained version control repository strategies using <b>Git</b> and automated server deployments using <b>Nginx</b> reverse proxies.", bullet_style))
    story.append(Spacer(1, 10))

    # --- EDUCATION SECTION ---
    story.append(Paragraph("EDUCATION", section_style))
    story.append(Paragraph("<b>Bachelor of Science in Computer Science & Engineering</b>", body_style))
    story.append(Paragraph("SRM Institute of Science & Technology | GPA: 3.85/4.00 (Graduated 2020)", body_style))

    # Build the document
    doc.build(story)
    print(f"Success! Elegant sample resume generated at: '{filename}'")

if __name__ == "__main__":
    generate_pdf()
