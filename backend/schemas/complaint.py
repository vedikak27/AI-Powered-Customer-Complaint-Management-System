"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum

class RiskLevelEnum(str, Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class ComplaintStatusEnum(str, Enum):
    DRAFT = "Draft"
    SUBMITTED = "Submitted"
    UNDER_REVIEW = "Under Review"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"

# Request schemas
class ComplaintCreateRequest(BaseModel):
    """Schema for creating a new complaint"""
    complaint_type: str
    product_name: str
    batch_lot_number: Optional[str] = None
    product_code: Optional[str] = None
    customer_name: str
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_location: Optional[str] = None
    description: str
    detailed_description: Optional[str] = None
    issue_location: Optional[str] = None
    date_reported: Optional[datetime] = None
    source: str = "form"
    created_by: Optional[str] = None

class ComplaintUpdateRequest(BaseModel):
    """Schema for updating a complaint"""
    complaint_type: Optional[str] = None
    product_name: Optional[str] = None
    batch_lot_number: Optional[str] = None
    product_code: Optional[str] = None
    customer_name: Optional[str] = None
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    customer_location: Optional[str] = None
    description: Optional[str] = None
    detailed_description: Optional[str] = None
    issue_location: Optional[str] = None
    findings: Optional[str] = None
    status: Optional[ComplaintStatusEnum] = None
    assigned_to: Optional[str] = None

class RiskAssessmentRequest(BaseModel):
    """Schema for AI risk assessment"""
    complaint_id: str
    complaint_description: str
    product_name: str
    complaint_type: str

class RiskAssessmentResponse(BaseModel):
    """Schema for AI risk assessment response"""
    complaint_id: str
    risk_level: RiskLevelEnum
    risk_score: float
    reasoning: str
    recommendations: List[str]

class ComplaintSummaryResponse(BaseModel):
    """Response schema for complaint details"""
    id: int
    complaint_id: str
    complaint_type: str
    product_name: str
    customer_name: str
    description: str
    risk_level: RiskLevelEnum
    risk_score: float
    risk_reasoning: Optional[str]
    status: ComplaintStatusEnum
    date_received: datetime
    created_at: datetime
    source: str

    class Config:
        from_attributes = True

class PDFParseRequest(BaseModel):
    """Schema for PDF parsing request"""
    # File is handled separately via multipart form
    source: str = "pdf"

class PDFParseResponse(BaseModel):
    """Schema for PDF parse response"""
    extracted_data: dict
    confidence_score: float
    parsed_complaint: Optional[ComplaintCreateRequest] = None

class BulkComplaintResponse(BaseModel):
    """Schema for bulk complaint retrieval"""
    total: int
    page: int
    page_size: int
    complaints: List[ComplaintSummaryResponse]

class AuditLogEntry(BaseModel):
    """Schema for audit log entries"""
    id: int
    complaint_id: str
    action: str
    changed_by: Optional[str]
    old_value: Optional[str]
    new_value: Optional[str]
    timestamp: datetime

    class Config:
        from_attributes = True
