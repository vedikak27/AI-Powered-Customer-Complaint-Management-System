"""
Script to load sample complaint data into database for testing and demo
Run this after setting up the database to populate it with realistic complaints
"""

import sys
import os
import uuid
from datetime import datetime, timedelta

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.database import SessionLocal
from models.complaint import Complaint, ComplaintStatus, RiskLevelEnum
from utils.sample_complaints import get_sample_complaints, get_risk_test_vectors
from agents.risk_assessment_agent import assess_complaint_risk_sync

def load_sample_data(with_ai_assessment=True):
    """Load sample complaints into database"""
    
    print("=" * 70)
    print("Loading Sample Pharmaceutical Complaints")
    print("=" * 70)
    
    db = SessionLocal()
    sample_complaints = get_sample_complaints()
    loaded_count = 0
    errors = []
    
    for idx, sample in enumerate(sample_complaints, 1):
        try:
            print(f"\n[{idx}/{len(sample_complaints)}] Loading: {sample['product_name']}")
            
            # Create complaint record
            complaint = Complaint(
                complaint_id=f"COMP-{str(uuid.uuid4())[:8]}",
                complaint_type=sample["complaint_type"],
                product_name=sample["product_name"],
                batch_lot_number=sample["batch_lot_number"],
                customer_name=sample["customer_name"],
                customer_email=sample["customer_email"],
                customer_phone=sample["customer_phone"],
                customer_location=sample["customer_location"],
                description=sample["description"],
                detailed_description=sample["detailed_description"],
                issue_location=sample["issue_location"],
                status=ComplaintStatus.SUBMITTED,
                source="demo",
                date_received=datetime.utcnow() - timedelta(days=idx)
            )
            
            # Optionally run AI assessment
            if with_ai_assessment:
                print(f"  - Running AI assessment...")
                try:
                    assessment = assess_complaint_risk_sync(sample)
                    
                    # Map risk level string to enum
                    risk_level_map = {
                        "Critical": RiskLevelEnum.CRITICAL,
                        "High": RiskLevelEnum.HIGH,
                        "Medium": RiskLevelEnum.MEDIUM,
                        "Low": RiskLevelEnum.LOW
                    }
                    
                    complaint.risk_level = risk_level_map.get(
                        assessment.get("risk_level", "Medium"),
                        RiskLevelEnum.MEDIUM
                    )
                    complaint.risk_score = float(assessment.get("risk_score", 0.5))
                    complaint.risk_reasoning = assessment.get("reasoning", "")
                    
                    print(f"    ✓ {assessment['risk_level']} risk (score: {assessment['risk_score']:.2f})")
                    
                except Exception as e:
                    print(f"    ⚠ Assessment failed: {str(e)}")
                    complaint.risk_level = RiskLevelEnum.MEDIUM
                    complaint.risk_score = 0.5
            
            # Save to database
            db.add(complaint)
            db.commit()
            
            loaded_count += 1
            print(f"  ✓ Saved: {complaint.complaint_id}")
            
        except Exception as e:
            db.rollback()
            error_msg = f"Error loading complaint {idx}: {str(e)}"
            print(f"  ❌ {error_msg}")
            errors.append(error_msg)
    
    # Summary
    print("\n" + "=" * 70)
    print("LOAD SUMMARY")
    print("=" * 70)
    print(f"Loaded: {loaded_count}/{len(sample_complaints)} complaints")
    
    if errors:
        print(f"\nErrors ({len(errors)}):")
        for error in errors:
            print(f"  - {error}")
    
    # Show database stats
    print("\nDatabase Statistics:")
    total_complaints = db.query(Complaint).count()
    by_risk = db.query(Complaint.risk_level, db.func.count(Complaint.id)).group_by(
        Complaint.risk_level
    ).all()
    
    print(f"  Total Complaints: {total_complaints}")
    for risk_level, count in by_risk:
        print(f"    - {risk_level}: {count}")
    
    db.close()
    
    print("\n✓ Sample data loaded successfully!")
    print("\nNext steps:")
    print("  1. Start backend: uvicorn app.main:app --reload")
    print("  2. Start frontend: npm run dev")
    print("  3. Open http://localhost:5173 in browser")
    print("  4. Check Dashboard to see loaded complaints")
    
    return loaded_count == len(sample_complaints)

def clear_sample_data():
    """Clear all sample data from database"""
    
    print("\n" + "=" * 70)
    print("Clearing Sample Data")
    print("=" * 70)
    
    db = SessionLocal()
    
    try:
        # Delete all complaints from demo source
        deleted = db.query(Complaint).filter(Complaint.source == "demo").delete()
        db.commit()
        
        print(f"✓ Deleted {deleted} sample complaints")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error clearing data: {str(e)}")
    finally:
        db.close()

def show_statistics():
    """Show database statistics"""
    
    db = SessionLocal()
    
    print("\n" + "=" * 70)
    print("Database Statistics")
    print("=" * 70)
    
    total = db.query(Complaint).count()
    print(f"\nTotal Complaints: {total}")
    
    if total > 0:
        print("\nBy Risk Level:")
        by_risk = db.query(
            Complaint.risk_level,
            db.func.count(Complaint.id).label('count')
        ).group_by(Complaint.risk_level).all()
        
        for risk_level, count in by_risk:
            percentage = (count / total) * 100
            print(f"  {risk_level}: {count} ({percentage:.1f}%)")
        
        print("\nBy Status:")
        by_status = db.query(
            Complaint.status,
            db.func.count(Complaint.id).label('count')
        ).group_by(Complaint.status).all()
        
        for status, count in by_status:
            print(f"  {status}: {count}")
        
        print("\nBy Complaint Type:")
        by_type = db.query(
            Complaint.complaint_type,
            db.func.count(Complaint.id).label('count')
        ).group_by(Complaint.complaint_type).order_by(db.func.count(Complaint.id).desc()).all()
        
        for comp_type, count in by_type:
            print(f"  {comp_type}: {count}")
        
        print("\nRecent Complaints:")
        recent = db.query(Complaint).order_by(Complaint.created_at.desc()).limit(5).all()
        for complaint in recent:
            print(f"  - {complaint.product_name} ({complaint.risk_level}) - {complaint.created_at.strftime('%Y-%m-%d %H:%M')}")
    
    db.close()

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Manage sample complaint data",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python load_sample_data.py --load
  python load_sample_data.py --load --no-ai
  python load_sample_data.py --clear
  python load_sample_data.py --stats
        """
    )
    
    parser.add_argument(
        "--load",
        action="store_true",
        help="Load sample complaints into database"
    )
    
    parser.add_argument(
        "--no-ai",
        action="store_true",
        help="Skip AI assessment during load (faster)"
    )
    
    parser.add_argument(
        "--clear",
        action="store_true",
        help="Clear all sample data from database"
    )
    
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show database statistics"
    )
    
    args = parser.parse_args()
    
    if args.load:
        success = load_sample_data(with_ai_assessment=not args.no_ai)
        sys.exit(0 if success else 1)
    
    elif args.clear:
        clear_sample_data()
    
    elif args.stats:
        show_statistics()
    
    else:
        # Default: show help
        parser.print_help()
        print("\n" + "=" * 70)
        print("Quick Start:")
        print("=" * 70)
        print("\n1. Load sample data:")
        print("   python load_sample_data.py --load")
        print("\n2. View statistics:")
        print("   python load_sample_data.py --stats")
        print("\n3. Clear data:")
        print("   python load_sample_data.py --clear")
