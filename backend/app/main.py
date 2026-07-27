"""
FastAPI main application for the Complaint Management System
"""
import os
import uuid
from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import json
import tempfile
from typing import Optional, List

from backend.config.database import get_db, init_db, SessionLocal
from backend.models.complaint import Complaint, RiskLevelEnum, ComplaintStatus, ComplaintAuditLog
from backend.schemas.complaint import (
    ComplaintCreateRequest, 
    ComplaintUpdateRequest,
    RiskAssessmentResponse,
    ComplaintSummaryResponse,
    BulkComplaintResponse,
    AuditLogEntry
)
from backend.agents.risk_assessment_agent import assess_complaint_risk_sync
from backend.services.pdf_parser import PDFComplaintParser

# Initialize FastAPI app
app = FastAPI(
    title="Pharmaceutical Complaint Management System",
    description="AI-powered complaint management for pharmaceutical manufacturing",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize PDF parser
pdf_parser = PDFComplaintParser()

@app.on_event("startup")
def startup_event():
    """Initialize database on startup"""
    init_db()
    print("[v0] Database initialized")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "service": "Complaint Management System"}

# ==================== COMPLAINT ENDPOINTS ====================

@app.post("/api/complaints", response_model=ComplaintSummaryResponse)
async def create_complaint(
    request: ComplaintCreateRequest,
    db: Session = Depends(get_db)
):
    """
    Create a new complaint from form data
    """
    try:
        # Generate unique complaint ID
        complaint_id = f"COMP-{datetime.utcnow().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
        
        # Create complaint record
        complaint = Complaint(
            complaint_id=complaint_id,
            complaint_type=request.complaint_type,
            product_name=request.product_name,
            batch_lot_number=request.batch_lot_number,
            product_code=request.product_code,
            customer_name=request.customer_name,
            customer_email=request.customer_email,
            customer_phone=request.customer_phone,
            customer_location=request.customer_location,
            description=request.description,
            detailed_description=request.detailed_description,
            issue_location=request.issue_location,
            date_reported=request.date_reported or datetime.utcnow(),
            status=ComplaintStatus.DRAFT,
            source=request.source,
            created_by=request.created_by or "system"
        )
        
        db.add(complaint)
        db.commit()
        db.refresh(complaint)
        
        print(f"[v0] Complaint created: {complaint_id}")
        
        return complaint
        
    except Exception as e:
        db.rollback()
        print(f"[v0] Error creating complaint: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/complaints/parse-pdf")
async def parse_pdf_complaint(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Parse complaint from PDF file
    """
    try:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        # Parse PDF
        parse_result = pdf_parser.parse_pdf(temp_file_path)
        
        # Clean up temp file
        os.unlink(temp_file_path)
        
        if not parse_result["success"]:
            raise HTTPException(status_code=400, detail=parse_result.get("error", "PDF parsing failed"))
        
        # Extract data
        extracted_data = parse_result["extracted_data"]
        
        # Create complaint from extracted data
        complaint_id = f"COMP-{datetime.utcnow().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
        
        complaint = Complaint(
            complaint_id=complaint_id,
            complaint_type=extracted_data.get("complaint_type", "Unknown"),
            product_name=extracted_data.get("product_name", "Unknown"),
            batch_lot_number=extracted_data.get("batch_lot_number"),
            product_code=extracted_data.get("product_code"),
            customer_name=extracted_data.get("customer_name", "Not provided"),
            customer_email=extracted_data.get("customer_email"),
            customer_phone=extracted_data.get("customer_phone"),
            customer_location=extracted_data.get("customer_location"),
            description=extracted_data.get("description", ""),
            detailed_description=extracted_data.get("detailed_description", ""),
            issue_location=extracted_data.get("issue_location"),
            date_reported=datetime.utcnow(),
            status=ComplaintStatus.DRAFT,
            source="pdf",
            created_by="pdf_parser"
        )
        
        db.add(complaint)
        db.commit()
        db.refresh(complaint)
        
        print(f"[v0] PDF complaint created: {complaint_id}")
        
        return {
            "success": True,
            "complaint_id": complaint_id,
            "extracted_data": extracted_data,
            "confidence_score": parse_result["confidence_score"],
            "complaint": complaint
        }
        
    except Exception as e:
        db.rollback()
        print(f"[v0] Error parsing PDF: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/complaints/{complaint_id}", response_model=ComplaintSummaryResponse)
async def get_complaint(
    complaint_id: str,
    db: Session = Depends(get_db)
):
    """Retrieve a complaint by ID"""
    complaint = db.query(Complaint).filter(Complaint.complaint_id == complaint_id).first()
    
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    
    return complaint

@app.get("/api/complaints", response_model=BulkComplaintResponse)
async def list_complaints(
    skip: int = 0,
    limit: int = 10,
    status: Optional[str] = None,
    risk_level: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """List complaints with filtering"""
    query = db.query(Complaint)
    
    if status:
        query = query.filter(Complaint.status == status)
    
    if risk_level:
        query = query.filter(Complaint.risk_level == risk_level)
    
    total = query.count()
    complaints = query.offset(skip).limit(limit).all()
    
    return {
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit,
        "complaints": complaints
    }

@app.put("/api/complaints/{complaint_id}", response_model=ComplaintSummaryResponse)
async def update_complaint(
    complaint_id: str,
    request: ComplaintUpdateRequest,
    db: Session = Depends(get_db)
):
    """Update complaint information"""
    complaint = db.query(Complaint).filter(Complaint.complaint_id == complaint_id).first()
    
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    
    # Update fields
    if request.complaint_type:
        complaint.complaint_type = request.complaint_type
    if request.product_name:
        complaint.product_name = request.product_name
    if request.batch_lot_number:
        complaint.batch_lot_number = request.batch_lot_number
    if request.product_code:
        complaint.product_code = request.product_code
    if request.customer_name:
        complaint.customer_name = request.customer_name
    if request.description:
        complaint.description = request.description
    if request.detailed_description:
        complaint.detailed_description = request.detailed_description
    if request.findings:
        complaint.findings = request.findings
    if request.status:
        complaint.status = ComplaintStatus[request.status.value]
    if request.assigned_to:
        complaint.assigned_to = request.assigned_to
    
    complaint.updated_at = datetime.utcnow()
    
    db.commit()
    db.refresh(complaint)
    
    print(f"[v0] Complaint updated: {complaint_id}")
    
    return complaint

# ==================== AI RISK ASSESSMENT ENDPOINTS ====================

@app.post("/api/complaints/{complaint_id}/assess-risk")
async def assess_risk(
    complaint_id: str,
    db: Session = Depends(get_db)
):
    """
    Run AI risk assessment on a complaint using LangGraph + Groq
    """
    try:
        # Fetch complaint
        complaint = db.query(Complaint).filter(Complaint.complaint_id == complaint_id).first()
        
        if not complaint:
            raise HTTPException(status_code=404, detail="Complaint not found")
        
        # Prepare complaint data for AI assessment
        complaint_data = {
            "complaint_type": complaint.complaint_type,
            "product_name": complaint.product_name,
            "batch_lot_number": complaint.batch_lot_number or "",
            "description": complaint.description,
            "detailed_description": complaint.detailed_description or "",
            "customer_name": complaint.customer_name,
            "customer_location": complaint.customer_location or "",
        }
        
        print(f"[v0] Starting risk assessment for {complaint_id}")
        
        # Run AI assessment
        assessment_result = assess_complaint_risk_sync(complaint_data)
        
        # Update complaint with assessment results
        complaint.risk_level = assessment_result["risk_level"]
        complaint.risk_score = assessment_result["risk_score"]
        complaint.risk_reasoning = assessment_result["reasoning"]
        complaint.updated_at = datetime.utcnow()
        
        # Store recommendations in a structured format
        recommendations_json = json.dumps({
            "key_concerns": assessment_result.get("key_concerns", []),
            "recommendations": assessment_result.get("recommendations", [])
        })
        
        # Note: Using findings field to store full recommendations
        complaint.findings = recommendations_json
        
        db.commit()
        db.refresh(complaint)
        
        print(f"[v0] Risk assessment completed: {complaint_id}, Risk Level: {assessment_result['risk_level']}")
        
        return {
            "complaint_id": complaint_id,
            "risk_level": assessment_result["risk_level"],
            "risk_score": assessment_result["risk_score"],
            "reasoning": assessment_result["reasoning"],
            "key_concerns": assessment_result.get("key_concerns", []),
            "recommendations": assessment_result.get("recommendations", [])
        }
        
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        print(f"[v0] Error in risk assessment: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ==================== UTILITY ENDPOINTS ====================

@app.get("/api/complaints/{complaint_id}/audit-log")
async def get_audit_log(
    complaint_id: str,
    db: Session = Depends(get_db)
):
    """Get audit log for a complaint"""
    logs = db.query(ComplaintAuditLog).filter(
        ComplaintAuditLog.complaint_id == complaint_id
    ).order_by(ComplaintAuditLog.timestamp.desc()).all()
    
    return [
        AuditLogEntry(
            id=log.id,
            complaint_id=log.complaint_id,
            action=log.action,
            changed_by=log.changed_by,
            old_value=log.old_value,
            new_value=log.new_value,
            timestamp=log.timestamp
        )
        for log in logs
    ]

@app.delete("/api/complaints/{complaint_id}")
async def delete_complaint(
    complaint_id: str,
    db: Session = Depends(get_db)
):
    """Delete a complaint (soft delete by marking as closed)"""
    complaint = db.query(Complaint).filter(Complaint.complaint_id == complaint_id).first()
    
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    
    complaint.status = ComplaintStatus.CLOSED
    complaint.updated_at = datetime.utcnow()
    
    db.commit()
    
    return {"message": "Complaint closed successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
