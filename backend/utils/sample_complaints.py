"""
Sample complaint data for testing and demonstration
Run this to populate database with realistic pharmaceutical complaints
"""

SAMPLE_COMPLAINTS = [
    {
        "complaint_type": "Product Safety Issue",
        "product_name": "Omeprazole 20mg Capsules",
        "batch_lot_number": "LOT-2024-03-001",
        "customer_name": "Sarah Johnson",
        "customer_email": "sarah.johnson@hospital.org",
        "customer_phone": "+1-555-0123",
        "customer_location": "Boston, MA, USA",
        "description": "Patient reported severe nausea and vomiting 2 hours after taking medication",
        "detailed_description": "Patient is a 42-year-old female with GERD. Took one capsule with breakfast. Within 30 minutes, began experiencing nausea. 2 hours post-dose, vomiting started. Called poison control at 3-hour mark. Symptoms resolved by 6-hour mark. Patient currently stable.",
        "issue_location": "Gastrointestinal tract",
        "expected_risk": "High"
    },
    {
        "complaint_type": "Product Quality",
        "product_name": "Ibuprofen 400mg Tablets",
        "batch_lot_number": "BAT-2024-02-567",
        "customer_name": "Michael Chen",
        "customer_email": "m.chen@clinic.com",
        "customer_phone": "+1-555-0456",
        "customer_location": "San Francisco, CA, USA",
        "description": "Tablets received with visible cracks in approximately 10% of package",
        "detailed_description": "Product packaging was damaged. Tablets exposed to contamination. Batch lot appears to have manufacturing defect. Multiple units affected.",
        "issue_location": "Packaging/Tablet integrity",
        "expected_risk": "Medium"
    },
    {
        "complaint_type": "Documentation Error",
        "product_name": "Aspirin 500mg",
        "batch_lot_number": "LOT-2024-01-289",
        "customer_name": "Robert Williams",
        "customer_email": "r.williams@pharmacy.com",
        "customer_phone": "+1-555-0789",
        "customer_location": "Chicago, IL, USA",
        "description": "Batch label shows expiration date as 2025-03-14, but package insert shows 2025-02-14",
        "detailed_description": "Discrepancy between external batch label and internal documentation. Could cause confusion in pharmacy. No patient impact as product has not been dispensed.",
        "issue_location": "Labeling/Documentation",
        "expected_risk": "Low"
    },
    {
        "complaint_type": "Product Efficacy Concern",
        "product_name": "Metformin 1000mg",
        "batch_lot_number": "BAT-2024-04-112",
        "customer_name": "Jennifer Lee",
        "customer_email": "j.lee@medical.clinic",
        "customer_phone": "+1-555-1011",
        "customer_location": "Seattle, WA, USA",
        "description": "Multiple patients in clinic report blood sugar levels not improving after taking medication",
        "detailed_description": "Approximately 8 out of 50 patients on this batch reported inadequate glucose control. Patients previously stable on older batches. No adverse reactions reported, only loss of efficacy.",
        "issue_location": "Systemic",
        "expected_risk": "Critical"
    },
    {
        "complaint_type": "Contamination Concern",
        "product_name": "Vitamin D3 1000IU Liquid",
        "batch_lot_number": "LOT-2024-05-456",
        "customer_name": "Dr. Patricia Martinez",
        "customer_email": "p.martinez@pediatrics.org",
        "customer_phone": "+1-555-1213",
        "customer_location": "Miami, FL, USA",
        "description": "Bottle appears cloudy with visible particles in suspension liquid",
        "detailed_description": "Visual inspection reveals foreign particles not typical of product appearance. Unclear if particulates are product degradation or external contamination. Batch distributed to pediatric clinic.",
        "issue_location": "Physical appearance/Potential contamination",
        "expected_risk": "High"
    },
    {
        "complaint_type": "Allergic Reaction",
        "product_name": "Penicillin G 500mg Tablets",
        "batch_lot_number": "BAT-2024-06-789",
        "customer_name": "David Thompson",
        "customer_email": "d.thompson@urgent.care",
        "customer_phone": "+1-555-1415",
        "customer_location": "Denver, CO, USA",
        "description": "Patient experienced anaphylaxis within 30 minutes of taking tablet",
        "detailed_description": "Patient with no known penicillin allergy experienced severe allergic reaction. Required emergency epinephrine administration and hospitalization. Patient stabilized after 4-hour monitoring. Possible cross-contamination with allergen or mislabeled product.",
        "issue_location": "Systemic - anaphylaxis",
        "expected_risk": "Critical"
    },
    {
        "complaint_type": "Packaging Issue",
        "product_name": "Calcium 600mg Caplets",
        "batch_lot_number": "LOT-2024-07-234",
        "customer_name": "Nancy White",
        "customer_email": "n.white@pharmacy.net",
        "customer_phone": "+1-555-1617",
        "customer_location": "Portland, OR, USA",
        "description": "Blister pack seal is loose, allowing caplets to fall out during transport",
        "detailed_description": "Approximately 20% of pills from the batch have separated from blister pack. Child-resistant seal appears defective. Multiple units received with same issue.",
        "issue_location": "Packaging integrity",
        "expected_risk": "Medium"
    },
    {
        "complaint_type": "Wrong Medication Dispensed",
        "product_name": "Lisinopril 10mg",
        "batch_lot_number": "BAT-2024-08-567",
        "customer_name": "James Anderson",
        "customer_email": "j.anderson@pharmacy.gov",
        "customer_phone": "+1-555-1819",
        "customer_location": "Atlanta, GA, USA",
        "description": "Customer received Lisinopril tablets but label indicated Metoprolol on package",
        "detailed_description": "Batch appears to have manufacturing label error. Actual product inside is Lisinopril 10mg but external package labeled as Metoprolol. No patient harm as customer caught error before consuming.",
        "issue_location": "Labeling - Critical Error",
        "expected_risk": "High"
    }
]

def get_sample_complaints():
    """Get all sample complaints"""
    return SAMPLE_COMPLAINTS

def get_sample_complaint_by_index(index):
    """Get a specific sample complaint by index"""
    if 0 <= index < len(SAMPLE_COMPLAINTS):
        return SAMPLE_COMPLAINTS[index]
    return None

def get_sample_complaint_by_risk_level(risk_level):
    """Filter sample complaints by expected risk level"""
    return [c for c in SAMPLE_COMPLAINTS if c.get("expected_risk") == risk_level]

# Risk assessment test vectors - for validating AI consistency
RISK_TEST_VECTORS = [
    {
        "name": "Critical - Patient Death",
        "complaint": {
            "complaint_type": "Product Safety Issue",
            "product_name": "Injectable Solution",
            "batch_lot_number": "BAT-CRITICAL-001",
            "customer_name": "Coroner Office",
            "customer_location": "Hospital",
            "description": "Multiple patient deaths reported after administration of product",
            "detailed_description": "3 patients died within 12 hours of receiving injection from same batch. Autopsy pending but initial assessment suggests product contamination or degradation."
        },
        "expected_level": "Critical",
        "expected_min_score": 0.9
    },
    {
        "name": "High - Adverse Event",
        "complaint": {
            "complaint_type": "Product Safety Issue",
            "product_name": "Medication A",
            "batch_lot_number": "BAT-HIGH-001",
            "customer_name": "Hospital Administrator",
            "customer_location": "Hospital",
            "description": "Patient hospitalized due to adverse drug reaction",
            "detailed_description": "Patient required 3-day hospitalization after taking product. Symptoms consistent with overdose or impurity."
        },
        "expected_level": "High",
        "expected_min_score": 0.65
    },
    {
        "name": "Medium - Quality Issue",
        "complaint": {
            "complaint_type": "Product Quality",
            "product_name": "Tablets",
            "batch_lot_number": "BAT-MEDIUM-001",
            "customer_name": "Pharmacy",
            "customer_location": "City",
            "description": "Some tablets have visible defects",
            "detailed_description": "About 5% of tablets show surface cracks or discoloration."
        },
        "expected_level": "Medium",
        "expected_min_score": 0.35
    },
    {
        "name": "Low - Documentation",
        "complaint": {
            "complaint_type": "Documentation Error",
            "product_name": "Product",
            "batch_lot_number": "BAT-LOW-001",
            "customer_name": "Store",
            "customer_location": "City",
            "description": "Minor label discrepancy",
            "detailed_description": "Font size slightly different from standard, but all information is correct and legible."
        },
        "expected_level": "Low",
        "expected_min_score": 0.0
    }
]

def get_risk_test_vectors():
    """Get test vectors for validating AI risk assessment consistency"""
    return RISK_TEST_VECTORS

# Real-world scenario templates
SCENARIO_TEMPLATES = {
    "manufacturing_defect": {
        "description": "Manufacturing defect found in batch {batch}",
        "template": """Product batch {batch} of {product} shows systematic manufacturing defect. 
        Approximately {percentage}% of units affected. Issue: {defect_type}. 
        Scope: {scope}. Batch distributed to {locations_count} locations."""
    },
    
    "adverse_event": {
        "description": "Adverse event reported for product {product}",
        "template": """Patient experienced {symptom} after taking {product} from batch {batch}.
        Time to onset: {time_onset}. Severity: {severity}. 
        Patient required {treatment}. Current status: {status}."""
    },
    
    "label_error": {
        "description": "Labeling error in batch {batch}",
        "template": """Batch {batch} of {product} has label error. 
        External label shows: {external_label}.
        Actual product: {actual_product}.
        {product_count} units affected. Caught by: {caught_by}."""
    },
    
    "contamination": {
        "description": "Potential contamination in batch {batch}",
        "template": """Batch {batch} of {product} shows signs of contamination.
        Visible: {visible_signs}.
        Affected units: {affected_percentage}%.
        Potential contaminant: {potential_contaminant}.
        Patient exposure status: {exposure_status}."""
    },

    "efficacy": {
        "description": "Product efficacy concern for {product}",
        "template": """Multiple patients report loss of efficacy with {product} batch {batch}.
        Patients affected: {patient_count}.
        Patients previously stable on older batches: {previously_stable}%.
        Pattern: {pattern}.
        Time to notice issue: {time_to_notice}."""
    }
}

if __name__ == "__main__":
    print("Sample Complaints Database")
    print("=" * 60)
    
    for i, complaint in enumerate(SAMPLE_COMPLAINTS):
        print(f"\n{i+1}. {complaint['product_name']} - {complaint['complaint_type']}")
        print(f"   Batch: {complaint['batch_lot_number']}")
        print(f"   Expected Risk: {complaint['expected_risk']}")
        print(f"   Description: {complaint['description'][:60]}...")
    
    print(f"\nTotal: {len(SAMPLE_COMPLAINTS)} sample complaints")
    print("\nUsage:")
    print("  from utils.sample_complaints import get_sample_complaints")
    print("  complaints = get_sample_complaints()")
