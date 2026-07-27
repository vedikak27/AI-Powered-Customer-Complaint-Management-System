"""
SQLAlchemy models for the Complaint Management System
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Enum, Boolean
from sqlalchemy.orm import relationship
import enum
from backend.config.database import Base

class RiskLevelEnum(str, enum.Enum):
    """Risk classification levels"""
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class ComplaintStatus(str, enum.Enum):
    """Complaint workflow status"""
    DRAFT = "Draft"
    SUBMITTED = "Submitted"
    UNDER_REVIEW = "Under Review"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

class Complaint(Base):
    """Main complaint record"""
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(String(50), unique=True, index=True)
    
    # Complaint Information
    complaint_type = Column(String(100), nullable=False)  # e.g., "Product Quality", "Safety", "Documentation"
    date_received = Column(DateTime, default=datetime.utcnow, nullable=False)
    date_reported = Column(DateTime, nullable=True)
    
    # Product Information
    product_name = Column(String(255), nullable=False)
    batch_lot_number = Column(String(100), nullable=True)
    product_code = Column(String(50), nullable=True)
    
    # Customer Information
    customer_name = Column(String(255), nullable=False)
    customer_email = Column(String(255), nullable=True)
    customer_phone = Column(String(20), nullable=True)
    customer_location = Column(String(255), nullable=True)
    
    # Complaint Details
    description = Column(Text, nullable=False)
    detailed_description = Column(Text, nullable=True)
    issue_location = Column(String(255), nullable=True)
    findings = Column(Text, nullable=True)
    
    # AI Assessment Fields
    risk_level = Column(Enum(RiskLevelEnum), default=RiskLevelEnum.MEDIUM, nullable=False)
    risk_score = Column(Float, default=0.0)
    risk_reasoning = Column(Text, nullable=True)
    
    # Completeness Assessment
    completeness_score = Column(Float, default=0.0)
    missing_fields = Column(Text, nullable=True)  # JSON string
    
    # Duplicate Detection
    is_potential_duplicate = Column(Boolean, default=False)
    duplicate_complaint_ids = Column(Text, nullable=True)  # JSON string
    
    # Status and Workflow
    status = Column(Enum(ComplaintStatus), default=ComplaintStatus.DRAFT, nullable=False)
    assigned_to = Column(String(255), nullable=True)
    
    # CAPA Information
    capa_recommended = Column(Boolean, default=False)
    capa_recommendations = Column(Text, nullable=True)  # JSON string
    capa_id = Column(String(50), nullable=True)
    
    # Summary
    complaint_summary = Column(Text, nullable=True)
    
    # Metadata
    created_by = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    source = Column(String(50), default="form")  # form, pdf, email
    
    def __repr__(self):
        return f"<Complaint(id={self.id}, complaint_id={self.complaint_id}, risk_level={self.risk_level})>"

class ComplaintAuditLog(Base):
    """Audit trail for complaint modifications"""
    __tablename__ = "complaint_audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(String(50), nullable=False, index=True)
    action = Column(String(100), nullable=False)
    changed_by = Column(String(255), nullable=True)
    old_value = Column(Text, nullable=True)
    new_value = Column(Text, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f"<AuditLog(complaint_id={self.complaint_id}, action={self.action})>"

class AIAssessmentCache(Base):
    """Cache for AI assessments to avoid redundant processing"""
    __tablename__ = "ai_assessment_cache"
    
    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(String(50), unique=True, nullable=False, index=True)
    risk_assessment = Column(Text, nullable=True)  # JSON string
    completeness_check = Column(Text, nullable=True)  # JSON string
    duplicate_check = Column(Text, nullable=True)  # JSON string
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f"<AIAssessmentCache(complaint_id={self.complaint_id})>"
