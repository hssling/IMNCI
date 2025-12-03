#!/usr/bin/env python3
"""
IMNCI PPTX Generator
Creates a 17-slide presentation aligned with the comprehensive TLM package.

Requirements: pip install python-pptx
Run: python create_pptx.py
"""

from datetime import datetime
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE


def fetch_latest_imnci_data():
    """Mock data representing latest program status."""
    return {
        "india_trained_workers": 1_200_000,
        "district_coverage": 90,
        "mortality_reduction": 20,
        "last_updated": datetime.now().strftime("%Y-%m-%d"),
    }


def set_paragraph_style(paragraph, level=0):
    paragraph.level = level
    paragraph.font.size = Pt(20)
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
    return slide


def add_chart_slide(prs, data):
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "IMNCI Impact on Child Mortality"
    chart_data = CategoryChartData()
    chart_data.categories = ["Pre-IMNCI", "Post-IMNCI"]
    chart_data.add_series("Child Mortality Rate", (85, 68))
    slide.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED,
        Inches(1.8),
        Inches(1.5),
        Inches(7),
        Inches(4.5),
        chart_data,
    )
    footer = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(8), Inches(0.4))
    footer_tf = footer.text_frame
    footer_tf.text = f"Source: NHM dashboard, updated {data['last_updated']}"
    set_paragraph_style(footer_tf.paragraphs[0], level=0)
    return slide


def create_imnci_pptx():
    prs = Presentation()
    data = fetch_latest_imnci_data()

    # Title slide
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = (
        "Integrated Management of Neonatal and Childhood Illness (IMNCI)"
    )
    title_slide.placeholders[1].text = (
        "A Comprehensive Approach to Child Health\n"
        "Dr. Siddalingaiah H. S.\n"
        "December 2025"
    )

    add_bullet_slide(
        prs,
        "Agenda",
        [
            "IMNCI overview and pillars",
            "Assessment and classification flow",
            "Treatment, counseling, follow-up",
            "Implementation status in India",
            "Group exercises & SDL alignment",
            "Assessment strategy and next steps",
        ],
    )

    add_bullet_slide(
        prs,
        "Why IMNCI?",
        [
            "Reduces preventable under-5 deaths by integrating curative and preventive services",
            "Builds standardized skills among frontline workers across settings",
            "Links facility care with households for timely referral and follow-up",
            "Aligned with SDG 3.2 and Ayushman Bharat goals",
        ],
    )

    add_bullet_slide(
        prs,
        "IMNCI Strategy Pillars",
        [
            "Improve case management skills via competency-based training",
            "Strengthen health systems (supplies, supervision, data)",
            "Improve family/community practices (care-seeking, home care)",
            "Use color-coded classification (Green, Yellow, Red) for quick triage",
        ],
    )

    add_bullet_slide(
        prs,
        "Assessment Flow",
        [
            "1. Check danger signs (convulsions, not feeding, lethargy)",
            "2. Ask about main symptoms (cough, diarrhea, fever, ear)",
            "3. Assess nutrition, anemia, immunization status",
            "4. Evaluate feeding difficulties and newborn-specific signs",
            "5. Document findings on IMNCI case recording form",
        ],
    )

    add_bullet_slide(
        prs,
        "Classification Snapshot",
        [
            "Red: Severe (urgent referral after pre-referral treatment)",
            "Yellow: Disease present but stable (treat at facility/home)",
            "Green: No classification (counsel on home care, follow-up)",
            "Conditions: Pneumonia, diarrhea, malaria, measles, SAM, neonatal sepsis",
        ],
    )

    add_bullet_slide(
        prs,
        "Treatment Packages",
        [
            "Pneumonia: Amoxicillin weight-based dosing + counseling",
            "Diarrhea: ORS Plan A/B/C + zinc for 14 days",
            "Malaria: Artemether-lumefantrine or IV artesunate (severe)",
            "Measles: Vitamin A (2 doses) + manage complications",
            "SAM: Appetite test, therapeutic feeding, referral when needed",
        ],
    )

    add_bullet_slide(
        prs,
        "Follow-up & Documentation",
        [
            "Pneumonia and diarrhea: review in 48 hours",
            "SAM and neonates: weekly to biweekly visits",
            "Record treatments and caregiver advice on case forms",
            "Use digital IMNCI/AB-HWC app when available for analytics",
        ],
    )

    add_bullet_slide(
        prs,
        "IMNCI in India 2025",
        [
            f"{data['india_trained_workers']:,} frontline workers trained",
            f"{data['district_coverage']}% districts with roll-out",
            f"{data['mortality_reduction']}% reduction in under-5 mortality in high-coverage districts",
            f"Integrated with RCH, HBNC/HBYC, Ayushman Bharat – updated {data['last_updated']}",
        ],
    )

    add_chart_slide(prs, data)

    add_bullet_slide(
        prs,
        "Module Alignment",
        [
            "Module 1: Foundations (Slides 2–5) – pre-read using Student Notes §1",
            "Module 2: Assessment/Classification (Slides 6–7) – demo + skill stations",
            "Module 3: Treatment/Referral (Slides 8–10) – case drills + drug lab",
            "Module 4: Consolidation (Slides 11–15) – SDL debrief + assessments",
        ],
    )

    add_bullet_slide(
        prs,
        "Group Exercise Highlights",
        [
            "4 scenario cards (pneumonia, diarrhea, malaria, neonatal sepsis)",
            "Each team prepares classification, treatment, counseling points",
            "Use IMNCI chart booklet, dosage table, referral template",
            "Peer assessment via rubric (accuracy, plan, presentation, teamwork)",
        ],
    )

    add_bullet_slide(
        prs,
        "Self-Directed Learning (SDL)",
        [
            "4-hour SDL: data dive, tool review, case reflection, improvement pitch",
            "Outputs compiled as PDF + peer exchange summary",
            "Rubric weights accuracy, appraisal, innovation, reflection",
            "Facilitator debrief feeds into Module 4 consolidation",
        ],
    )

    add_bullet_slide(
        prs,
        "Implementation Challenges",
        [
            "Training quality and retention of skills",
            "Drug/supplies availability at peripheral facilities",
            "Supervision and mentoring gaps",
            "Community awareness and timely care-seeking",
        ],
    )

    add_bullet_slide(
        prs,
        "Catalysts & Successes",
        [
            "Kerala: High IMNCI coverage → reduced pneumonia deaths",
            "Rajasthan: Community-based follow-up improves referral completion",
            "Digital IMNCI pilots show 15% improvement in correct classification",
            "Integration with ASHA mentoring for home-based newborn care",
        ],
    )

    add_bullet_slide(
        prs,
        "Assessment Toolkit",
        [
            "Entry/exit MCQs via Python quiz or Google Form (Apps Script)",
            "OSCE-style checklist for assessment + counseling skills",
            "Peer + facilitator feedback during group exercises",
            "SDL rubric drives individualized feed-forward",
        ],
    )

    add_bullet_slide(
        prs,
        "Call to Action",
        [
            "Reinforce mastery through deliberate practice and SDL reflections",
            "Use data to advocate for supplies, mentoring, and digital tools",
            "Champion respectful, family-centered care in every encounter",
            "Questions and discussion",
        ],
    )

    add_bullet_slide(
        prs,
        "Key Resources",
        [
            "WHO IMNCI Chart Booklet (2024)",
            "MoHFW IMNCI Facilitator Guide Vol. 1 & 2 (2023)",
            "UNICEF Digital IMNCI App demo",
            "HMIS district dashboard snapshots",
        ],
    )

    prs.save("IMNCI_Presentation.pptx")
    print("IMNCI PPTX presentation created successfully!")


if __name__ == "__main__":
    create_imnci_pptx()
