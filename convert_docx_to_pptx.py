#!/usr/bin/env python3
"""
Convert SEMINAR ON IMNCI.docx to professional PPTX presentation

Requirements: pip install python-pptx
Run: python convert_docx_to_pptx.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt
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
    print(f"Found {len(sections)} sections")

    for title, content_part in sections:
        bullets = parse_section_content(content_part)
        print(f"Adding slide: {title} with {len(bullets)} bullets")
        add_bullet_slide(prs, title, bullets)

    prs.save("IMNCI_L/SEMINAR_ON_IMNCI.pptx")
    print("PPTX presentation created successfully as IMNCI_L/SEMINAR_ON_IMNCI.pptx")

if __name__ == "__main__":
    print("Starting conversion script")
    # The content from the DOCX
    docx_content = """
📘 SEMINAR ON IMNCI

Duration: 45–60 minutesTarget: MBBS/UHs/InternsDepartments: Community Medicine, Pediatrics, Public Health



1. INTRODUCTION

IMNCI = Integrated Management of Neonatal and Childhood Illness

India’s adaptation of WHO’s IMCI, expanded to include neonates (0–59 days)

Focuses on reducing under-five morbidity & mortality, especially due to:

ARI/Pneumonia

Diarrhoea

Malnutrition

Malaria

Measles

Sepsis & birth asphyxia in neonates

Why IMNCI?

Under-five mortality dominated by a few preventable illnesses

Fragmented care causes missed diagnosis

IMNCI provides syndromic, evidence-based, quick assessment

Standardised case management at all levels: AWW, ANM, ASHA, Medical Officers



2. COMPONENTS OF IMNCI (India)

Improving case management skills of health workers

Strengthening health systems (supplies, referral linkages)

Improving family & community practices (breastfeeding, ORS, immunisation)



3. AGE CATEGORIES IN IMNCI

Young infants: 0–59 days

Children: 2 months – 5 years

Each has separate assessment, classification & treatment charts.



4. ASSESSMENT UNDER IMNCI

A. For Sick Child (2 months – 5 years)

Assess for general danger signs:

Not able to drink/breastfeed

Vomits everything

Convulsions

Lethargic or unconscious

Presence of even one = URGENT REFERRAL.

Main Symptoms

Cough/difficult breathing

Diarrhoea

Fever

Ear problems

Nutrition & anaemia

Immunisation status

Feeding problems (if <2 years)



B. For Young Infant (0–59 days)

Assess for:

Possible serious bacterial infection

Jaundice

Diarrhoea

Feeding problems

Low birth weight / preterm

Breastfeeding adequacy

General danger signs:

Not feeding well

Convulsions

Fast breathing (≥60/min)

Severe chest indrawing

Fever/hypothermia

Lethargy / movement only when stimulated



5. CLASSIFICATION (Colour Codes)

IMNCI uses three colours:

Colour

Meaning

Action

PINK

Severe illness / very severe disease

URGENT REFERRAL + pre-referral treatment

YELLOW

Moderate illness

Specific outpatient treatment

GREEN

Minor illness

Home care

Examples (Child 2 months–5 years)

Pneumonia → Yellow

Severe pneumonia → Pink

No pneumonia: cough/cold → Green

Examples (Young infant)

Possible serious bacterial infection → Pink

Local bacterial infection → Yellow

No infection → Green



6. TREATMENT PROTOCOLS UNDER IMNCI

A. Pneumonia Management

Severe pneumonia (Pink):

Pre-referral: Inj. ampicillin + gentamicin

Refer urgently

Pneumonia (Yellow):

Oral amoxicillin 40–50 mg/kg/day

Cough/cold (Green):

Home care, honey >1 yr, avoid antibiotics



B. Diarrhoea Management

Severe dehydration: Plan C

Some dehydration: Plan B

No dehydration: Plan A

Persistent diarrhoea: Zinc + feeding counselling

Dysentery: Cotrimoxazole/Ciprofloxacin (as per state)



C. Fever

Malaria endemic: RDT + antimalarials

Measles: Vitamin A therapy

Severe febrile disease: Pink → urgent referral



D. Ear Problems

Acute infection → Amoxicillin

Chronic discharge → Dry mopping, refer as needed



E. Malnutrition & Anaemia

Identify Severe Acute Malnutrition (SAM) using:

MUAC <11.5 cm

Weight-for-height <-3 SD

Bilateral oedema

SAM → Pink (urgent referral)Moderate malnutrition → YellowNormal → Green



F. Immunisation Under IMNCI

Check due vaccines per Universal Immunisation Programme (UIP)

Give catch-up whenever appropriate



7. IMNCI FOR YOUNG INFANTS (0–59 days)

A. Possible serious bacterial infection (PSBI) — Pink

Symptoms:

Not feeding well

Convulsions

Severe chest indrawing

Temp ≥38°C or <35.5°C

Fast breathing (≥60/min)

Treatment:

Pre-referral: Inj. ampicillin + gentamicin

Keep warm

Rapid referral



B. Jaundice

Severe jaundice: palms/soles yellow OR age <24 hrs → Pink

Jaundice: Yellow (review in 2 days)



C. Diarrhoea in young infants

Treat with ORS

Continue breastfeeding

Zinc in infants >6 months



8. FEEDING ASSESSMENT UNDER IMNCI

For <2-year-old child:

Breastfeeding adequacy

Positioning, attachment

Frequency

Complementary feeding after 6 months

Counsel mother according to deficiencies



9. REFERRAL GUIDELINES

Immediate referral if:

Any Pink sign

No improvement after treatment

Severe malnutrition complications

Severe dehydration

Neonatal PSBI

Pre-referral management:

First dose antibiotics

ORS initiation

Keep warm

Manage convulsions

Explain to mother



10. COUNSELLING UNDER IMNCI

Mothers are counselled on:

Continuing feeding during illness

Extra fluids

Danger signs

When to return immediately

Breastfeeding techniques

Hygiene, handwashing

Immunisation

Home care



11. IMNCI SKILLS CHECKLIST (Intern Practical Points)

Count respiratory rate correctly

Assess chest indrawing

Identify dehydration signs

Check for anaemia

MUAC measurement

Feeding assessment

Danger signs identification

Classification using chart booklet

Writing treatment plan

Communication with mother



12. CASE SCENARIO FOR SEMINAR

Case 1:A 15-month-old child with cough for 3 days, RR = 48/min, no chest indrawing, alert.

➡ Classification: Pneumonia (Yellow)➡ Treatment: Oral amoxicillin, return in 2 days

Case 2:28-day-old infant: fever 38.3°C, not feeding well.

➡ Classification: Possible serious bacterial infection (Pink)➡ Treatment: Pre-referral antibiotics + urgent referral



13. VIVA QUESTIONS (20+)

Define IMNCI and how it differs from IMCI.

Why are neonates included in India’s IMNCI?

What are general danger signs?

Respiratory rate cut-offs for pneumonia?

Classification colours?

Fast breathing cut-off for <2 months?

How to assess dehydration?

Why is zinc important in diarrhoea?

MUAC cut-off for SAM?

What is PSBI?

Plan A/B/C?

Signs of severe malnutrition?

Why give vitamin A in measles?

How to recognise severe jaundice?

Role of RDT in IMNCI?

What if child vomits ORS?

Complementary feeding recommendations?

Why counsel mothers?

Why is IMNCI syndromic?

Pre-referral management steps?



14. MCQs (10)

Fast breathing in <2 months is:≥60/min

MUAC <11.5 cm indicates:SAM

Severe pneumonia is classified as:Pink

Severe dehydration plan:Plan C

First-line drug for pneumonia:Amoxicillin

Danger sign:Convulsions

Jaundice appearing <24 hrs:Pink

Exclusive breastfeeding recommended until:6 months

Zinc supplementation duration:14 days

IMNCI includes:0–59 days AND 2 months–5 years



15. SEMINAR SCRIPT (3–4 minutes quick talk)

"IMNCI is India’s strategy for reducing neonatal and under-five mortality by integrating assessment, classification, and treatment of major childhood illnesses. It combines management of pneumonia, diarrhoea, malaria, measles, malnutrition, and ear infections for children aged 2 months–5 years, and adds neonatal infections, jaundice, hypothermia, and feeding problems for infants 0–59 days.Assessment begins with general danger signs, followed by specific symptoms, nutritional status, anaemia, and immunisation. Classification uses simple colour coding — Pink for severe disease needing referral, Yellow for outpatient treatment, and Green for home care.IMNCI emphasises early recognition, standardised treatment, counselling of caregivers, and strengthening health systems. It empowers frontline workers and ensures every child receives comprehensive, evidence-based care. In India, IMNCI plays a crucial role in achieving SDG targets for child survival and improving quality of care at all levels."
"""

    create_pptx_from_docx(docx_content)
