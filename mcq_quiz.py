#!/usr/bin/env python3
"""
Interactive MCQ Quiz for Integrated Management of Neonatal and Childhood Illness (IMNCI)
Features:
- 10 single-best-answer questions mapped to session modules
- Immediate feedback with rationale
- Score summary with competency flag
"""

from textwrap import fill

QUESTION_BANK = [
    {
        "module": "Foundations",
        "question": "What is the overarching aim of the IMNCI strategy?",
        "options": {
            "A": "Scale tertiary pediatric ICUs",
            "B": "Reduce under-5 mortality by integrating assessment, treatment, and community practices",
            "C": "Introduce new vaccines only",
            "D": "Limit care to neonatal intensive units"
        },
        "answer": "B",
        "rationale": "IMNCI integrates case management, health systems, and family practices to cut under-5 deaths."
    },
    {
        "module": "Assessment",
        "question": "Which danger sign requires immediate classification as red?",
        "options": {
            "A": "Cough for 2 days",
            "B": "Not able to drink or breastfeed",
            "C": "Fever <38°C",
            "D": "Mild ear pain"
        },
        "answer": "B",
        "rationale": "Inability to drink/breastfeed is a general danger sign mandating urgent referral."
    },
    {
        "module": "Assessment",
        "question": "Fast breathing threshold for infants 2–12 months according to IMNCI is:",
        "options": {
            "A": "≥30 breaths/min",
            "B": "≥40 breaths/min",
            "C": "≥50 breaths/min",
            "D": "≥60 breaths/min"
        },
        "answer": "C",
        "rationale": "For 2–12 months, ≥50 breaths/min is classified as fast breathing."
    },
    {
        "module": "Classification",
        "question": "A child with sunken eyes, drinks eagerly, and skin pinch goes back slowly is classified as:",
        "options": {
            "A": "Severe dehydration",
            "B": "No dehydration",
            "C": "Some dehydration",
            "D": "Persistent diarrhea"
        },
        "answer": "C",
        "rationale": "Combination of signs matches some dehydration (Plan B)."
    },
    {
        "module": "Treatment",
        "question": "Select the correct first-line treatment for IMNCI-classified pneumonia.",
        "options": {
            "A": "Cotrimoxazole every 24 hours",
            "B": "Amoxicillin 40 mg/kg/day divided twice daily for 5 days",
            "C": "IV ceftriaxone once",
            "D": "Paracetamol only"
        },
        "answer": "B",
        "rationale": "Oral amoxicillin dosed by weight is recommended for outpatient pneumonia."
    },
    {
        "module": "Treatment",
        "question": "Zinc supplementation for diarrhea in a 10-month-old should be:",
        "options": {
            "A": "5 mg daily for 5 days",
            "B": "10 mg daily for 10 days",
            "C": "20 mg daily for 14 days",
            "D": "30 mg once"
        },
        "answer": "C",
        "rationale": "Children ≥6 months receive 20 mg zinc daily for 14 days."
    },
    {
        "module": "Referral",
        "question": "Which element is NOT essential in an IMNCI referral note?",
        "options": {
            "A": "Treatments already provided",
            "B": "Vehicle registration number",
            "C": "Reason for referral",
            "D": "Caregiver contact details"
        },
        "answer": "B",
        "rationale": "Transport details optional; referral must include clinical info and caregiver contacts."
    },
    {
        "module": "Neonatal",
        "question": "Thermal care for a neonate with possible serious bacterial infection should include:",
        "options": {
            "A": "Immediate bathing",
            "B": "Skin-to-skin or warm transport with additional blankets",
            "C": "Exposure to air for cooling",
            "D": "Only increasing room humidity"
        },
        "answer": "B",
        "rationale": "Prevent hypothermia with skin-to-skin, warm clothing/blankets during referral."
    },
    {
        "module": "Implementation",
        "question": "Which indicator best measures quality of IMNCI implementation at facility level?",
        "options": {
            "A": "Number of beds",
            "B": "Percentage of red cases receiving documented referral",
            "C": "Annual drug budget",
            "D": "Total staff on payroll"
        },
        "answer": "B",
        "rationale": "Referral completion for red classifications reflects adherence to protocol."
    },
    {
        "module": "SDL",
        "question": "During SDL, students must propose an improvement idea. The plan is acceptable only if:",
        "options": {
            "A": "It focuses on purchasing advanced monitors",
            "B": "It includes a SMART objective and monitoring indicator",
            "C": "It has no link to IMNCI data",
            "D": "It depends solely on external funding"
        },
        "answer": "B",
        "rationale": "SDL rubric requires SMART objectives and measurable indicators tied to IMNCI gaps."
    },
]

PASS_THRESHOLD = 8  # out of 10


def ask_question(index, payload):
    """Display question, collect input, and return tuple(correct(bool), explanation)."""
    print(f"\nQuestion {index}: {payload['question']}")
    for letter, text in payload["options"].items():
        print(f"  {letter}. {text}")

    answer = input("Your answer (A/B/C/D): ").strip().upper()
    if answer == payload["answer"]:
        print("✅ Correct!")
        return True, payload["rationale"]
    print(f"❌ Incorrect. Correct answer: {payload['answer']}")
    return False, payload["rationale"]


def run_quiz():
    print("IMNCI MCQ Quiz")
    print("=" * 30)
    score = 0

    for idx, question in enumerate(QUESTION_BANK, start=1):
        is_correct, rationale = ask_question(idx, question)
        if is_correct:
            score += 1
        print(fill(f"Rationale: {rationale}", width=90))

    print("\n" + "=" * 30)
    print(f"Score: {score}/{len(QUESTION_BANK)} ({(score/len(QUESTION_BANK))*100:.1f}%)")

    if score >= PASS_THRESHOLD:
        print("Outcome: Competent – proceed to Module 4 consolidation.")
    else:
        print("Outcome: Needs revisit – redo Student Notes sections 2–4 and attempt again.")


if __name__ == "__main__":
    run_quiz()
