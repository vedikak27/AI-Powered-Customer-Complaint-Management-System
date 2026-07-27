# 📹 CompliAI - Complete Demo Workflow Guide

## Introduction

This guide provides a step-by-step walkthrough of the pharmaceutical complaint management system, demonstrating all key features and the complete AI workflow.

**Demo Duration:** 10-15 minutes  
**Setup Time:** Already complete from QUICKSTART.md

---

## Pre-Demo Checklist

Ensure all systems are running:

### Terminal 1: Backend (FastAPI)
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
# Should show: Uvicorn running on http://0.0.0.0:8000
```

### Terminal 2: Frontend (React)
```bash
cd frontend
npm run dev
# Should show: ➜  Local:   http://localhost:5173/
```

### Terminal 3: Browser
```
Open: http://localhost:5173
```

---

## Demo Flow

### Part 1: Dashboard Overview (1 minute)

**Goal:** Show the system dashboard and complaint statistics

#### Steps:
1. **Open Dashboard**
   - You're already here if you opened http://localhost:5173
   - Show the main dashboard page

2. **Highlight Key Sections:**
   - **Top Stats Cards:**
     - Total Complaints
     - Critical Complaints
     - High Risk Complaints
     - Resolved Complaints
   - **Recent Complaints Table:**
     - Shows complaint ID, product, risk level
     - Color-coded risk badges (Critical=red, High=orange, etc.)
   - **Sidebar Navigation:**
     - Dashboard (current)
     - New Complaint (will use next)
     - Complaints list (will use later)

3. **Point out Dashboard Features:**
   - Real-time statistics update
   - Risk level distribution
   - Complaint status tracking
   - Filter capabilities

**Demo Note:** "This dashboard gives us a quick overview of all complaints in the system with AI-powered risk classifications visible at a glance."

---

### Part 2: Create Complaint - Form Entry Method (3 minutes)

**Goal:** Create a complaint using direct form entry and demonstrate AI risk assessment

#### Steps:

1. **Navigate to New Complaint**
   - Click "New Complaint" in the left sidebar
   - You should see the complaint form with two tabs:
     - "Direct Entry" (form) - currently selected
     - "Upload PDF" (upload) - we'll demo this next

2. **Fill Out the Form**

   Fill in each field with realistic pharmaceutical data:

   **Complaint Information:**
   - **Complaint Type:** Select "Product Safety Issue"
   - **Date Received:** Today's date
   - **Date Reported:** Today's date (can be same or earlier)

   **Product Information:**
   - **Product Name:** "Omeprazole 20mg Capsules"
   - **Batch/Lot Number:** "LOT-2024-03-001"
   - **Product Code:** "OMP-20-CAP"

   **Customer Information:**
   - **Customer Name:** "Sarah Johnson"
   - **Email:** "sarah.johnson@hospital.org"
   - **Phone:** "+1-555-0123"
   - **Location:** "Boston, MA, USA"

   **Complaint Details:**
   - **Description:** "Patient reported severe nausea and vomiting 2 hours after taking medication. Symptoms lasted 4 hours. No prior history of adverse reactions to this product."

   - **Detailed Description:** "Patient is a 42-year-old female with GERD. Took one capsule with breakfast. Within 30 minutes, began experiencing nausea. 2 hours post-dose, vomiting started. Called poison control at 3-hour mark. Symptoms resolved by 6-hour mark. Patient currently stable."

   - **Issue Location:** "Gastrointestinal tract"

3. **Review Form Data**
   - Make sure all fields are filled
   - This demonstrates data validation

4. **Click "Analyze with AI"**
   - System will:
     1. Validate form data client-side
     2. Send to FastAPI backend
     3. Backend receives form data
     4. LangGraph agent processes complaint
     5. Groq LLM performs risk assessment (2-5 second wait)
     6. Results returned and displayed

5. **Wait for AI Assessment (2-5 seconds)**
   - Show the loading spinner while AI processes
   - **This is where the LangGraph + Groq integration happens!**

6. **Review Risk Assessment Results**

   The AI should display:

   - **Risk Level:** "High" (based on adverse reaction/patient harm)
   - **Risk Score:** 0.72 (out of 1.0)
   - **Risk Reasoning:** 
     ```
     "This complaint involves a potential adverse drug reaction with 
     documented symptoms affecting a patient. While the symptoms were 
     self-limiting, the involvement of poison control and the severity 
     of symptoms (vomiting) elevates this to HIGH risk. This requires 
     immediate investigation and potential reporting to regulatory bodies."
     ```
   - **Key Concerns:**
     - Potential adverse drug reaction (ADR)
     - Patient sought emergency guidance (poison control)
     - Symptoms consistent with drug toxicity
     - Batch-level investigation recommended
   
   - **Recommended Actions:**
     - Immediate batch hold pending investigation
     - Notify Quality Assurance department
     - File MedWatch report to FDA
     - Contact other customers who received same batch
     - Initiate root cause investigation

7. **Save the Complaint**
   - Click "Save Complaint"
   - System saves to MySQL database
   - Success toast appears: "Complaint saved successfully"

**Demo Note:** "Notice how the AI assessed multiple factors - patient harm, batch scope, regulatory implications. The risk level, score, and reasoning are all AI-generated through our LangGraph workflow using Groq's gemma2-9b-it model."

---

### Part 3: Create Complaint - PDF Upload Method (3 minutes)

**Goal:** Demonstrate PDF document parsing and AI analysis

#### Steps:

1. **Create Test PDF (Pre-Demo)**

   Before the demo, create a simple PDF with complaint information:
   
   **Option A: Create manually**
   - Use Word/Google Docs to create a document with text like:
     ```
     CUSTOMER COMPLAINT FORM
     
     Product: Ibuprofen 400mg Tablets
     Batch: BAT-2024-02-567
     Date: March 15, 2024
     
     Customer: Michael Chen
     Email: m.chen@clinic.com
     
     COMPLAINT DESCRIPTION:
     Customer received tablets with visible cracks in 10% of the package.
     Product packaging was damaged, allowing tablets to be exposed.
     Potential contamination risk. Defective batch.
     ```
   - Export as PDF
   
   **Option B: Use any PDF**
   - Any PDF with text will work for demo purposes

2. **Go to Upload Tab**
   - In the complaint form, click "Upload PDF" tab

3. **Upload PDF**
   - Drag and drop your test PDF into the upload zone
   - Or click to select file
   - System shows upload progress

4. **PDF Processing (Backend)**

   Behind the scenes:
   - PyPDF2 extracts text from PDF
   - Regex patterns identify fields:
     - Product name: "Ibuprofen 400mg Tablets"
     - Batch: "BAT-2024-02-567"
     - Date: "March 15, 2024"
     - Complaint text
   - Extraction confidence: ~80-90% for semi-structured PDFs

5. **Auto-Fill Form**
   - Extracted data appears in form fields
   - Show that:
     - Product name was extracted
     - Batch number was captured
     - Complaint description was populated
   - **Note:** Fields not confidently extracted show empty

6. **Manual Review & Correction**
   - Adjust any fields that weren't perfect
   - This is critical for compliance - AI assists but humans verify

7. **Fill Missing Fields**
   - Complete any fields that couldn't be auto-extracted:
     - Customer name: "Michael Chen"
     - Email: "m.chen@clinic.com"
     - Location: "San Francisco, CA"

8. **Run AI Analysis**
   - Click "Analyze with AI"
   - Similar to before, LangGraph processes

9. **Review PDF-Based Risk Assessment**

   Expected result:
   - **Risk Level:** "Medium" (defect issue, no direct patient harm yet)
   - **Risk Score:** 0.55
   - **Risk Reasoning:**
     ```
     "Product defect (cracks) affecting multiple units indicates 
     manufacturing or packaging quality issue. Potential contamination 
     risk and regulatory compliance concern. While no direct patient 
     harm reported, this requires investigation and potentially recall."
     ```
   - **Recommendations:**
     - Batch investigation for root cause
     - Quality audit of manufacturing line
     - Customer notification and product recall consideration

10. **Save This Complaint**
    - Click "Save Complaint"
    - Now you have 2 complaints in system

**Demo Note:** "Notice how the PDF parsing extracted key information and pre-filled the form. The AI then analyzed this complaint as a manufacturing quality issue rather than patient safety - the LangGraph workflow contextualizes the complaint appropriately for risk assessment."

---

### Part 4: View Complaints & Dashboard Updates (2 minutes)

**Goal:** Show how complaints appear in system and influence dashboard

#### Steps:

1. **Go to Dashboard**
   - Click "Dashboard" in sidebar
   - Notice stats updated:
     - Total Complaints: 2
     - High Risk: 1 (the adverse reaction)
     - Medium Risk: 1 (the defect)

2. **View Complaints Table**
   - Both complaints appear in recent complaints
   - Click on one complaint row

3. **View Complaint Detail Page**
   - Shows full complaint information
   - Displays AI assessment results
   - Shows:
     - Risk level badge
     - Risk score
     - Detailed reasoning
     - Key concerns
     - Recommended actions
   - Shows metadata:
     - Created date/time
     - Source (form vs PDF)
     - Complaint ID

4. **Show Edit Capability**
   - Click "Edit" button
   - Make small change (e.g., add note)
   - Save change
   - Show that timestamp updated

**Demo Note:** "All complaints are persistent in MySQL database with full audit trail. Each complaint has its own unique ID and complete history of modifications."

---

### Part 5: Backend Workflow Explanation (2 minutes)

**Goal:** Walk through the architecture and show code flow

#### Open Terminal and Show Logs

In the backend terminal, show:
```
INFO:     POST /api/complaints HTTP/1.1" 200 OK
INFO:     POST /api/complaints/123/assess-risk HTTP/1.1" 200 OK
```

#### Explain Architecture:

1. **Frontend to Backend:**
   - React component calls API
   - Redux dispatches action
   - API call via axios/fetch
   - Reaches FastAPI endpoint

2. **FastAPI Processing:**
   - Endpoint validates input (Pydantic schemas)
   - Saves raw complaint to MySQL
   - Calls LangGraph agent

3. **LangGraph Agent Workflow:**
   - Input: Complaint data
   - Step 1: Local severity analysis
     - Searches for safety keywords
     - Checks complaint type
     - Identifies batch scope
   - Step 2: Groq LLM Call
     - Sends complaint to Groq API
     - Uses gemma2-9b-it model
     - Gets JSON response with risk assessment
   - Step 3: Output
     - Parses risk level, score, reasoning
     - Stores in database
     - Returns to frontend

4. **Database Storage:**
   - Complaint saved in `complaints` table
   - AI assessment saved in `ai_assessments` table
   - Audit log created in `complaint_audit_logs` table

#### Show Key Code:

**Frontend (React + Redux):**
```javascript
// frontend/src/pages/ComplaintForm.jsx
const handleAnalyzeWithAI = async (data) => {
  dispatch(assessmentSlice.setLoading(true));
  const result = await ComplaintAPI.assessRisk(data);
  dispatch(assessmentSlice.setResult(result));
};
```

**Backend (FastAPI):**
```python
# backend/app/main.py
@app.post("/api/complaints/{id}/assess-risk")
def assess_risk(id: str, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(...).first()
    risk_assessment = assess_complaint_risk_sync(complaint)
    complaint.risk_level = risk_assessment.risk_level
    db.commit()
    return risk_assessment
```

**AI Agent (LangGraph):**
```python
# backend/agents/risk_assessment_agent.py
def assess_complaint_risk_sync(complaint_data):
    # Step 1: Extract severity indicators locally
    indicators = extract_complaint_severity_indicators(complaint_data)
    
    # Step 2: Build prompt with indicators
    prompt = build_risk_assessment_prompt(complaint_data, indicators)
    
    # Step 3: Call Groq LLM
    response = llm.invoke(prompt)
    
    # Step 4: Parse response
    result = json.loads(response.content)
    
    # Step 5: Return assessment
    return RiskAssessmentOutput(**result)
```

**Demo Note:** "The flow is: User fills form → Frontend validates → API sends to backend → LangGraph agent processes → Groq LLM assesses risk → Result saved to database → Frontend displays. This happens in 2-5 seconds end-to-end."

---

### Part 6: Advanced Features Demo (2 minutes)

#### Show Data Persistence

1. **Refresh Page**
   - Press F5 or Cmd+R
   - Complaints are still there (persistent in MySQL)
   - Redux state rebuilt from API

2. **Check Dashboard Stats**
   - Verify complaint counts persist
   - Data survives application restart

#### Show Database Directly (Optional)

In Terminal 3:
```bash
mysql -u root -p complaint_system

SELECT id, complaint_id, product_name, risk_level, risk_score 
FROM complaints 
ORDER BY created_at DESC;

# Shows both complaints with AI assessments
```

#### Show Scalability

- System can handle 1000s of complaints
- Pagination in dashboard (10 per page)
- Database indexes optimized for fast queries
- AI assessments cached to avoid reprocessing

---

## Demo Talking Points

### Technology Highlights

1. **Frontend: React + Redux**
   - Modern, responsive UI
   - Real-time state management
   - Form validation before API calls

2. **Backend: FastAPI**
   - High-performance Python framework
   - Async request handling
   - Pydantic automatic validation

3. **AI: LangGraph + Groq**
   - Multi-step workflow orchestration
   - Deterministic + semantic risk assessment
   - Fast inference (2-5 seconds)

4. **Database: MySQL**
   - Pharma-grade data persistence
   - Audit trails for compliance
   - Indexed queries for performance

### Pharmaceutical QMS Context

- **Complaint Module:** Standard in Quality Management Systems (ISO 13485, FDA 21 CFR Part 11)
- **Risk Assessment:** Required for regulatory compliance
- **Audit Trail:** Mandatory for traceability
- **Data Retention:** Typically 7-10 years for pharma

### AI Value Proposition

1. **Speed:** Risk assessment in seconds vs. hours manually
2. **Consistency:** AI applies same criteria to every complaint
3. **Scale:** Can process 100s of complaints daily
4. **Compliance:** Reasoning is documented and traceable
5. **Insights:** Aggregates patterns across all complaints

---

## Troubleshooting During Demo

### Issue: Backend not responding
```bash
# Check if backend is running
curl http://localhost:8000/health

# If not, restart:
# Kill: pkill -f "uvicorn app.main"
# Start: uvicorn app.main:app --reload
```

### Issue: Form validation fails
```bash
# Check browser console for errors
# F12 → Console tab → Look for errors
# Ensure all required fields are filled
```

### Issue: AI assessment takes too long (> 10 seconds)
```bash
# Groq API might be slow
# Check your Groq API key is valid:
# Visit https://console.groq.com/keys
```

### Issue: PDF extraction didn't work
```bash
# PDFs with images/scans (not OCR'd) won't extract
# Use text-based PDFs
# Backend logs: Check terminal for extraction details
```

---

## Post-Demo Discussion Points

### Customization Options
- Adjust risk assessment prompts for your products
- Add more complaint types
- Customize email alerts
- Integrate with your existing systems

### Extension Features
- Email complaint intake
- Webhook notifications
- Advanced analytics
- Machine learning for predictions
- Mobile app

### Production Deployment
- Cloud hosting (AWS, GCP, Azure)
- Docker containerization
- Database backups and disaster recovery
- Monitoring and alerting
- Performance optimization

---

## Demo Script Template

### Opening (30 seconds)
"We've built CompliAI, an AI-powered pharmaceutical complaint management system. In the next 10 minutes, I'll show you how it transforms customer complaints into actionable intelligence using AI-powered risk assessment. We'll create complaints from a form and a PDF, watch the AI analyze them, and see how the system keeps track of everything in our database."

### Middle (8 minutes)
[Follow steps from Part 1-6 above]

### Closing (1-2 minutes)
"To summarize: CompliAI gives us speed (assessments in seconds), consistency (AI applies same criteria), scale (handles 1000s of complaints), and compliance (full audit trail). The system is built on production-grade technology - React for the UI, FastAPI for the backend, LangGraph to orchestrate the AI workflow, and Groq for fast LLM inference. All data is safely stored in MySQL."

---

## Video Recording Tips

1. **Setup:**
   - Use 1080p or 1440p display
   - Zoom to 125-150% for readable text
   - Close other applications

2. **Recording:**
   - Use OBS Studio or QuickTime (macOS) / Xbox Game Bar (Windows)
   - Speak clearly about what you're doing
   - Point to UI elements as you interact
   - Show keyboard/terminal when explaining code

3. **Pacing:**
   - Go slowly through forms (1 field per 3 seconds)
   - Pause during AI processing to explain what's happening
   - Highlight key results

4. **Editing:**
   - Trim blank sections
   - Add text overlays for key points
   - Include time stamps

5. **Duration:**
   - Live demo: 10-15 minutes
   - With explanations: 15-20 minutes
   - With code walkthrough: 20-30 minutes

---

## Files to Reference During Demo

- **Frontend:** `/frontend/src/pages/ComplaintForm.jsx`
- **Backend:** `/backend/app/main.py`
- **AI Agent:** `/backend/agents/risk_assessment_agent.py`
- **Models:** `/backend/models/complaint.py`
- **API Docs:** `/docs/API_DOCUMENTATION.md`

---

## Success Criteria

By end of demo, audience should see:
- ✓ Form-based complaint creation
- ✓ PDF document parsing
- ✓ AI risk assessment (Critical/High/Medium/Low)
- ✓ Dashboard with statistics
- ✓ Persistent data storage
- ✓ Full audit trail
- ✓ Responsive, professional UI
- ✓ Production-ready code

---

**Ready to demo? Start with Part 1 above!**

Questions or issues? Check `QUICKSTART.md` or `docs/API_DOCUMENTATION.md`
