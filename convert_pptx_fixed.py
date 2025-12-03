#!/usr/bin/env python3
"""
Convert SEMINAR ON IMNCI.docx to professional PPTX presentation

Requirements: pip install python-pptx
Run: python convert_pptx_fixed.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import re

def set_paragraph_style(paragraph, level=0):
    paragraph.level = level
    paragraph.font.size = Pt(18)  # Smaller for more content
    paragraph.font.bold = False

def add_bullet_slide(prs, title, bullet_lines):
    """Create a title + bullet slide. bullet_lines can contain tuples(text, level)."""
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    text_frame = slide.shapes.placeholders[1].text_frame
    text_frame.clear()
    for idx, entry in enumerate(bullet_lines):
        text, level = entry if isinstance(entry, tuple) else (entry, 0)
        paragraph = text_frame.paragraphs[0] if idx == 0 else text_frame.add_paragraph()
        paragraph.text = text
        set_paragraph_style(paragraph, level)
        # Color coding for classification section
        if "CLASSIFICATION" in title:
            if text.startswith("PINK"):
                paragraph.font.color.rgb = RGBColor(255,182,193)  # LightPink
            elif text.startswith("YELLOW"):
                paragraph.font.color.rgb = RGBColor(255,255,0)  # Yellow
            elif text.startswith("GREEN"):
                paragraph.font.color.rgb = RGBColor(0,255,0)  # Green
    return slide

def parse_content_to_sections(content):
    # Split by major sections (numbers followed by dots)
    sections = re.split(r'(\d+\. [^\n]+)', content)
    section_data = []
    for i in range(1, len(sections), 2):
        title = sections[i].strip()
        content_part = sections[i+1].strip() if i+1 < len(sections) else ""
        section_data.append((title, content_part))
    return section_data

def parse_section_content(content):
    lines = content.split('\n')
    bullets = []
    current_level = 0
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Detect levels: A. B. sublevels
        if re.match(r'[A-Z]\.', line):
            current_level = 1
            bullets.append((line, current_level))
        elif re.match(r'[a-z]\.', line) or re.match(r'\d+\.', line) or line.startswith('➡'):
            current_level = 2
            bullets.append((line, current_level))
        else:
            bullets.append((line, current_level))
    return bullets

def create_pptx_from_docx(content):
    prs = Presentation()

    # Title slide
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = "📘 SEMINAR ON IMNCI"
    title_slide.placeholders[1].text = (
        "Duration: 45–60 minutes\n"
        "Target: MBBS/UHs/Interns\n"
        "Departments: Community Medicine, Pediatrics, Public Health"
    )

    # Parse content
    sections = parse_content_to_sections(content)


    for title, content_part in sections:
        bullets = parse_section_content(content_part)
        add_bullet_slide(prs, title, bullets)

    prs.save("SEMINAR_ON_IMNCI.pptx")
    print("PPTX presentation created successfully as SEMINAR_ON_IMNCI.pptx")

if __name__ == "__main__":
    # Read the content from the file
    with open("docx_content.txt", "r") as file:
        docx_content = file.read()

    create_pptx_from_docx(docx_content)
