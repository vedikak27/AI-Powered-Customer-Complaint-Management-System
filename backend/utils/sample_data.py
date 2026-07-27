"""
Sample data for testing and demonstration purposes.
"""

SAMPLE_COMPLAINTS = [
    {
        "complaint_type": "Safety",
        "product_name": "Amoxicillin 500mg Capsules",
        "batch_number": "AX-2024-001",
        "customer_name": "St. Mary's Hospital",
        "customer_email": "quality@stmarys.com",
        "customer_phone": "+1-555-0101",
        "description": "Patient reported severe allergic reaction after taking Amoxicillin 500mg capsules. Symptoms included rash, swelling, and difficulty breathing. The patient was treated in the emergency department.",
        "date_reported": "2024-01-15"
    },
    {
        "complaint_type": "Quality",
        "product_name": "Metformin 1000mg Tablets",
        "batch_number": "MF-2024-045",
        "customer_name": "City Pharmacy Network",
        "customer_email": "compliance@citypharmacy.com",
        "customer_phone": "+1-555-0102",
        "description": "Multiple bottles of Metformin tablets found with improper packaging. Tablets appear to be loose in the bottle rather than in blister packs. This affects 50 units from batch MF-2024-045.",
        "date_reported": "2024-01-16"
    },
    {
        "complaint_type": "Efficacy",
        "product_name": "Lisinopril 10mg Tablets",
        "batch_number": "LS-2024-012",
        "customer_name": "Regional Medical Center",
        "customer_email": "pharmacare@rmc.com",
        "customer_phone": "+1-555-0103",
        "description": "Several patients reported that blood pressure was not controlled adequately with Lisinopril 10mg from this batch. Previous batches showed better efficacy. Recommend investigation into manufacturing parameters.",
        "date_reported": "2024-01-17"
    },
    {
        "complaint_type": "Labeling",
        "product_name": "Aspirin 325mg Tablets",
        "batch_number": "AS-2024-098",
        "customer_name": "Veterans Hospital",
        "customer_email": "qc@vhospital.org",
        "customer_phone": "+1-555-0104",
        "description": "Label on bottle shows incorrect lot number. Label states lot AS-2024-097 but actual batch is AS-2024-098. Storage instructions also partially illegible. This batch represents 100 units.",
        "date_reported": "2024-01-18"
    },
    {
        "complaint_type": "Safety",
        "product_name": "Ibuprofen 200mg Tablets",
        "batch_number": "IB-2024-055",
        "customer_name": "Children's Hospital",
        "customer_email": "safety@childrens.org",
        "customer_phone": "+1-555-0105",
        "description": "Pediatric patient experienced severe gastrointestinal bleeding after taking Ibuprofen 200mg tablets from this batch. Patient is 8 years old and should not have been given this dosage strength.",
        "date_reported": "2024-01-19"
    }
]

SAMPLE_PDF_TEXT = """
CUSTOMER COMPLAINT REPORT

Date of Receipt: January 20, 2024
Complaint ID: SAMPLE-2024-001

PRODUCT INFORMATION:
Product Name: Ciprofloxacin 500mg Tablets
Batch/Lot Number: CP-2024-033
Quantity Affected: 2 bottles (200 tablets)
Date of Purchase: January 10, 2024

CUSTOMER INFORMATION:
Received from: Central Pharmacy Wholesaler
Contact Person: John Smith
Phone: +1-555-0200
Email: john.smith@centralpharmacy.com

COMPLAINT DETAILS:
Our pharmacy received two bottles of Ciprofloxacin 500mg tablets from batch CP-2024-033. Upon opening the first bottle, we noticed that approximately 20% of the tablets appeared to have color variation. Some tablets were darker than others, suggesting potential contamination or process variation.

Furthermore, when we conducted a spot check for tablet hardness, several tablets crumbled easily when handled, indicating they may not meet USP hardness requirements. This is concerning as these tablets are prescribed to patients with serious infections.

We request immediate investigation into batch CP-2024-033 production records and recommend quarantine of this batch pending your investigation.

Recommendation: Patient safety is paramount. We recommend contacting all healthcare facilities that received this batch.
"""

SAMPLE_ASSESSMENT_RESPONSE = {
    "risk_level": "High",
    "confidence_score": 82.5,
    "reasoning": [
        "Product failure involves physical integrity (color variation and crumbling tablets)",
        "Direct patient safety concern - compromised antibiotic efficacy",
        "Multiple units affected (approximately 40 tablets)",
        "Antibiotic product - any efficacy issues directly impact patient outcomes"
    ],
    "recommended_actions": [
        "Immediate quarantine of batch CP-2024-033",
        "Conduct root cause analysis of tablet manufacturing process",
        "Notify all recipients of this batch",
        "Perform in-vitro dissolution testing",
        "Consider customer communication and potential recall"
    ],
    "severity_indicators": [
        "Critical - Product efficacy compromised",
        "Patient Safety - Antibiotic treatment failure risk",
        "Batch Isolation - Multiple units affected"
    ]
}


def get_sample_complaints():
    """Get list of sample complaints for testing."""
    return SAMPLE_COMPLAINTS


def get_sample_pdf_text():
    """Get sample PDF text for testing PDF parsing."""
    return SAMPLE_PDF_TEXT


def get_sample_assessment():
    """Get sample AI assessment response."""
    return SAMPLE_ASSESSMENT_RESPONSE


PHARMACEUTICAL_KEYWORDS = [
    "adverse event",
    "allergic reaction",
    "contamination",
    "defective",
    "discoloration",
    "efficacy",
    "expiration",
    "foreign material",
    "ineffective",
    "injury",
    "labeling error",
    "manufacturing defect",
    "patient harm",
    "quality issue",
    "recall",
    "safety concern",
    "tampered",
    "variant",
    "weakness"
]

COMPLAINT_TYPE_INDICATORS = {
    "Safety": [
        "adverse event", "allergic", "injury", "harm", "death", 
        "hospitalization", "emergency", "poison", "toxic"
    ],
    "Quality": [
        "defective", "contamination", "discoloration", "crumbling",
        "variant", "broken", "damaged", "foreign material"
    ],
    "Efficacy": [
        "ineffective", "not working", "weak", "insufficient",
        "no relief", "no improvement", "doesn't work"
    ],
    "Labeling": [
        "label", "instructions", "illegible", "error", "wrong",
        "misprinted", "missing information"
    ],
    "Packaging": [
        "package", "box", "bottle", "seal", "damaged packaging",
        "improper storage"
    ]
}
