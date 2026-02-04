from faker import Faker
import random
import json
from datetime import datetime, timedelta

fake = Faker()

def generate_mock_case():
    """Generate a synthetic ICSR case"""
    reactions = ['headache', 'nausea', 'fatigue', 'rash', 'dizziness', 'fever']
    drugs = ['MedicaX', 'TheraZol', 'CureAll', 'VitaFix']
    sources = ['call_center', 'email', 'social_media', 'ehr']
    
    return {
        "case_id": fake.uuid4(),
        "source_channel": random.choice(sources),
        "patient_narrative": fake.paragraph(nb_sentences=3),
        "suspected_drug": random.choice(drugs),
        "reported_reaction": random.choice(reactions),
        "event_date": (datetime.now() - timedelta(days=random.randint(1, 30))).isoformat(),
        "patient_age": random.randint(18, 85),
        "received_date": datetime.now().isoformat()
    }

def mock_ai_evaluation(case_data):
    """Simulate AI analysis - simple rule-based"""
    narrative = case_data['patient_narrative'].lower()
    drug = case_data['suspected_drug'].lower()
    reaction = case_data['reported_reaction'].lower()
    
    # Simple rule: if drug and reaction both mentioned, flag as AE
    is_ae = drug in narrative and reaction in narrative
    confidence = random.uniform(0.7, 0.95) if is_ae else random.uniform(0.3, 0.6)
    
    return {
        "prediction": "AE" if is_ae else "Non-AE",
        "confidence": round(confidence, 3),
        "extracted_entities": {
            "drug": drug,
            "reaction": reaction
        },
        "model_version": "mock-ai-v1.0"
    }