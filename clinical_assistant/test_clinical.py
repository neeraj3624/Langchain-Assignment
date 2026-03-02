"""
Test script for Clinical Assistant
"""

import os
from clinical_assistant import ClinicalAssistant

def test_clinical_note():
    """Test clinical note generation."""
    print("\n" + "="*70)
    print("🧪 TEST 1: Clinical Note Generation")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY not set. Skipping test.")
        return
    
    assistant = ClinicalAssistant()
    
    patient_info = {
        "patient_id": "TEST001",
        "chief_complaint": "Headache",
        "symptoms": ["headache", "nausea", "sensitivity to light"],
        "duration": "3 days",
        "vitals": "BP 120/80, HR 72, Temp 98.6F"
    }
    
    print("\n📝 Generating clinical note...")
    note = assistant.generate_clinical_note(patient_info)
    print("\n✅ Result:")
    print("-" * 70)
    print(note)
    print("-" * 70)


def test_differential_diagnosis():
    """Test differential diagnosis."""
    print("\n" + "="*70)
    print("🧪 TEST 2: Differential Diagnosis")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY not set. Skipping test.")
        return
    
    assistant = ClinicalAssistant()
    
    symptoms = ["fever", "cough", "fatigue", "body aches"]
    
    print(f"\n🔍 Analyzing symptoms: {', '.join(symptoms)}")
    diagnosis = assistant.suggest_differential_diagnosis(symptoms)
    print("\n✅ Result:")
    print("-" * 70)
    print(diagnosis)
    print("-" * 70)


def test_medical_term():
    """Test medical term explanation."""
    print("\n" + "="*70)
    print("🧪 TEST 3: Medical Term Explanation")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY not set. Skipping test.")
        return
    
    assistant = ClinicalAssistant()
    
    term = "hypertension"
    
    print(f"\n📖 Explaining: {term}")
    explanation = assistant.explain_medical_term(term, "patient")
    print("\n✅ Result:")
    print("-" * 70)
    print(explanation)
    print("-" * 70)


def test_lab_analysis():
    """Test lab results analysis."""
    print("\n" + "="*70)
    print("🧪 TEST 4: Lab Results Analysis")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY not set. Skipping test.")
        return
    
    assistant = ClinicalAssistant()
    
    lab_results = {
        "WBC": "12.5 x10^9/L (High)",
        "Hemoglobin": "14.2 g/dL (Normal)",
        "Glucose": "145 mg/dL (High)",
        "Creatinine": "1.1 mg/dL (Normal)"
    }
    
    print("\n🧪 Analyzing lab results...")
    analysis = assistant.analyze_lab_results(lab_results)
    print("\n✅ Result:")
    print("-" * 70)
    print(analysis)
    print("-" * 70)


def test_patient_education():
    """Test patient education generation."""
    print("\n" + "="*70)
    print("🧪 TEST 5: Patient Education")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  OPENAI_API_KEY not set. Skipping test.")
        return
    
    assistant = ClinicalAssistant()
    
    topic = "diabetes"
    
    print(f"\n📚 Generating patient education for: {topic}")
    education = assistant.generate_patient_education(topic)
    print("\n✅ Result:")
    print("-" * 70)
    print(education[:500] + "..." if len(education) > 500 else education)
    print("-" * 70)


def run_all_tests():
    """Run all tests."""
    print("\n" + "="*70)
    print("🏥 CLINICAL ASSISTANT - TEST SUITE")
    print("="*70)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  OPENAI_API_KEY not found!")
        print("Set it in .env file or environment variable")
        print("\nTests will be skipped.")
        return
    
    tests = [
        test_clinical_note,
        test_differential_diagnosis,
        test_medical_term,
        test_lab_analysis,
        test_patient_education
    ]
    
    for test in tests:
        try:
            test()
        except Exception as e:
            print(f"\n❌ Test failed: {e}")
    
    print("\n" + "="*70)
    print("✅ All tests completed!")
    print("="*70)


if __name__ == "__main__":
    run_all_tests()
