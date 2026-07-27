"""
Test script for validating LangGraph AI agent and end-to-end workflow
Run this after backend is setup to verify everything works
"""

import os
import sys
import json
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_groq_connection():
    """Test connection to Groq API"""
    print("\n[TEST 1] Testing Groq API Connection...")
    print("-" * 50)
    
    from langchain_groq import ChatGroq
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ FAILED: GROQ_API_KEY not set in .env")
        return False
    
    try:
        llm = ChatGroq(
            model="gemma2-9b-it",
            api_key=api_key,
            temperature=0.7,
            max_tokens=256
        )
        
        # Try a simple test
        response = llm.invoke("Say 'Hello from Groq' in one sentence.")
        print(f"✓ Groq Connection Successful!")
        print(f"  Response: {response.content[:100]}...")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_database_connection():
    """Test database connection"""
    print("\n[TEST 2] Testing Database Connection...")
    print("-" * 50)
    
    try:
        from config.database import engine, SessionLocal
        
        # Try to connect
        with engine.connect() as connection:
            result = connection.execute("SELECT 1")
            print("✓ Database Connection Successful!")
            
        # Try to create session
        db = SessionLocal()
        db.close()
        print("✓ SQLAlchemy Session Created Successfully!")
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        print(f"   Check DATABASE_URL in .env: {os.getenv('DATABASE_URL')}")
        return False

def test_models():
    """Test database models"""
    print("\n[TEST 3] Testing Database Models...")
    print("-" * 50)
    
    try:
        from models.complaint import Complaint, ComplaintAuditLog, AIAssessmentCache
        from config.database import Base, engine
        
        # Create tables
        Base.metadata.create_all(bind=engine)
        print("✓ Tables Created Successfully!")
        
        # Verify tables exist
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        expected_tables = ['complaints', 'complaint_audit_logs', 'ai_assessment_cache']
        for table in expected_tables:
            if table in tables:
                print(f"✓ Table '{table}' exists")
            else:
                print(f"❌ Table '{table}' missing")
                return False
        
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_severity_extraction():
    """Test severity indicator extraction"""
    print("\n[TEST 4] Testing Severity Indicator Extraction...")
    print("-" * 50)
    
    try:
        from agents.risk_assessment_agent import extract_complaint_severity_indicators
        
        # Test case 1: Safety complaint
        test_complaint_1 = {
            "description": "Patient experienced severe adverse reaction with hospitalization",
            "detailed_description": "Took medication, admitted to hospital, treated for toxicity",
            "complaint_type": "Product Safety Issue"
        }
        
        indicators_1 = extract_complaint_severity_indicators(test_complaint_1)
        print(f"✓ Test Case 1 (Safety): {indicators_1}")
        
        assert indicators_1["mentions_safety"] == True
        assert indicators_1["mentions_patient_harm"] == True
        print("  ✓ Safety indicators detected correctly")
        
        # Test case 2: Quality complaint
        test_complaint_2 = {
            "description": "Product damaged upon delivery",
            "detailed_description": "Box had defect, tablets were broken",
            "complaint_type": "Product Quality"
        }
        
        indicators_2 = extract_complaint_severity_indicators(test_complaint_2)
        print(f"✓ Test Case 2 (Quality): {indicators_2}")
        
        assert indicators_2["mentions_product_defect"] == True
        print("  ✓ Quality indicators detected correctly")
        
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_batch_scope_analysis():
    """Test batch scope analysis"""
    print("\n[TEST 5] Testing Batch Scope Analysis...")
    print("-" * 50)
    
    try:
        from agents.risk_assessment_agent import check_batch_scope
        
        # Test case 1: Single unit
        test_complaint_1 = {
            "description": "One tablet damaged in my package"
        }
        
        scope_1 = check_batch_scope(test_complaint_1)
        print(f"✓ Test Case 1 (Single Unit): {scope_1}")
        
        # Test case 2: Batch issue
        test_complaint_2 = {
            "description": "All tablets in batch BAT-001 have discoloration. Multiple customers reported same issue."
        }
        
        scope_2 = check_batch_scope(test_complaint_2)
        print(f"✓ Test Case 2 (Batch Issue): {scope_2}")
        
        assert scope_2["is_batch_related"] == True
        assert scope_2["scope"] == "multiple_units"
        print("  ✓ Batch scope detected correctly")
        
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        return False

def test_full_risk_assessment():
    """Test complete risk assessment workflow"""
    print("\n[TEST 6] Testing Full Risk Assessment Workflow...")
    print("-" * 50)
    
    try:
        from agents.risk_assessment_agent import assess_complaint_risk_sync
        
        # High-risk complaint (adverse reaction)
        high_risk_complaint = {
            "complaint_type": "Product Safety Issue",
            "product_name": "Aspirin 500mg",
            "batch_lot_number": "LOT-2024-001",
            "customer_name": "Jane Smith",
            "customer_location": "New York, NY",
            "description": "Patient reported severe allergic reaction to medication",
            "detailed_description": "Patient took one tablet and within 15 minutes experienced anaphylaxis. Required emergency medical attention. Patient hospitalized for 24 hours. Currently stable."
        }
        
        print("Processing high-risk complaint...")
        assessment = assess_complaint_risk_sync(high_risk_complaint)
        
        print(f"\n✓ Assessment Complete!")
        print(f"  Risk Level: {assessment['risk_level']}")
        print(f"  Risk Score: {assessment['risk_score']}")
        print(f"  Reasoning: {assessment['reasoning'][:200]}...")
        print(f"  Key Concerns: {assessment['key_concerns']}")
        print(f"  Recommendations: {assessment['recommendations']}")
        
        # Verify output structure
        required_fields = ['risk_level', 'risk_score', 'reasoning', 'key_concerns', 'recommendations']
        for field in required_fields:
            if field not in assessment:
                print(f"❌ Missing field: {field}")
                return False
        
        # Verify risk level is valid
        valid_levels = ['Critical', 'High', 'Medium', 'Low']
        if assessment['risk_level'] not in valid_levels:
            print(f"❌ Invalid risk level: {assessment['risk_level']}")
            return False
        
        print("\n✓ All fields validated successfully!")
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_create_complaint_workflow():
    """Test complete workflow: create complaint -> assess risk -> save"""
    print("\n[TEST 7] Testing Complete Complaint Workflow...")
    print("-" * 50)
    
    try:
        from config.database import SessionLocal
        from models.complaint import Complaint, RiskLevelEnum
        from agents.risk_assessment_agent import assess_complaint_risk_sync
        import uuid
        
        # Create test complaint
        complaint_data = {
            "complaint_type": "Product Quality",
            "product_name": "Ibuprofen 400mg",
            "batch_lot_number": "BAT-2024-050",
            "customer_name": "Test Customer",
            "customer_email": "test@example.com",
            "customer_location": "Test City",
            "description": "Product arrived with visible cracks in tablets",
            "detailed_description": "10% of tablets in batch show surface cracks. Packaging was damaged."
        }
        
        print("1. Creating complaint in database...")
        db = SessionLocal()
        
        complaint = Complaint(
            complaint_id=f"COMP-{str(uuid.uuid4())[:8]}",
            complaint_type=complaint_data["complaint_type"],
            product_name=complaint_data["product_name"],
            batch_lot_number=complaint_data["batch_lot_number"],
            customer_name=complaint_data["customer_name"],
            customer_email=complaint_data["customer_email"],
            customer_location=complaint_data["customer_location"],
            description=complaint_data["description"],
            detailed_description=complaint_data["detailed_description"],
            source="test"
        )
        
        db.add(complaint)
        db.commit()
        complaint_id = complaint.id
        print(f"  ✓ Complaint created with ID: {complaint_id}")
        
        print("2. Running AI risk assessment...")
        assessment = assess_complaint_risk_sync(complaint_data)
        print(f"  ✓ Assessment completed: {assessment['risk_level']} risk")
        
        print("3. Updating complaint with assessment results...")
        complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
        complaint.risk_level = assessment['risk_level']
        complaint.risk_score = assessment['risk_score']
        complaint.risk_reasoning = assessment['reasoning']
        
        db.commit()
        print("  ✓ Complaint updated in database")
        
        print("4. Retrieving complaint to verify...")
        saved_complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
        print(f"  ✓ Retrieved complaint: {saved_complaint.complaint_id}")
        print(f"    - Risk Level: {saved_complaint.risk_level}")
        print(f"    - Risk Score: {saved_complaint.risk_score}")
        
        db.close()
        
        print("\n✓ Complete workflow successful!")
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def run_all_tests():
    """Run all tests"""
    print("=" * 60)
    print("CompliAI - AI Agent Integration Tests")
    print("=" * 60)
    
    tests = [
        ("Groq API Connection", test_groq_connection),
        ("Database Connection", test_database_connection),
        ("Database Models", test_models),
        ("Severity Extraction", test_severity_extraction),
        ("Batch Scope Analysis", test_batch_scope_analysis),
        ("Full Risk Assessment", test_full_risk_assessment),
        ("Complete Workflow", test_create_complaint_workflow),
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"\n❌ CRITICAL ERROR in {test_name}: {str(e)}")
            results[test_name] = False
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✓ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready for demo.")
        return True
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. See details above.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
