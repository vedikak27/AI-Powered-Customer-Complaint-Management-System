# API Documentation

## Base URL
```
http://localhost:8000/api
```

## Authentication
Currently, the API does not require authentication. Production deployment should implement proper auth mechanisms.

---

## Endpoints

### 1. Create Complaint

**POST** `/complaints`

Create a new complaint via direct form submission.

#### Request Body
```json
{
  "complaint_type": "Product Quality",
  "product_name": "Ibuprofen 400mg",
  "batch_lot_number": "B2024001",
  "product_code": "IBU-001",
  "customer_name": "John Doe",
  "customer_email": "john@example.com",
  "customer_phone": "+1-555-0000",
  "customer_location": "New York, NY",
  "description": "Product discoloration observed",
  "detailed_description": "Customer reported...",
  "issue_location": "Warehouse A",
  "source": "form",
  "created_by": "system"
}
```

#### Response (200 OK)
```json
{
  "id": 1,
  "complaint_id": "COMP-20240101-abc12345",
  "complaint_type": "Product Quality",
  "product_name": "Ibuprofen 400mg",
  "customer_name": "John Doe",
  "description": "Product discoloration observed",
  "risk_level": "Medium",
  "risk_score": 0.0,
  "status": "Draft",
  "date_received": "2024-01-01T12:00:00",
  "created_at": "2024-01-01T12:00:00",
  "source": "form"
}
```

---

### 2. Parse and Upload PDF

**POST** `/complaints/parse-pdf`

Upload a PDF document to extract complaint information automatically.

#### Request
```
Content-Type: multipart/form-data
file: <PDF file>
```

#### Response (200 OK)
```json
{
  "success": true,
  "complaint_id": "COMP-20240101-xyz98765",
  "extracted_data": {
    "complaint_type": "Safety",
    "product_name": "Aspirin 500mg",
    "batch_lot_number": "B2024002",
    "customer_name": "Jane Smith",
    "customer_email": "jane@clinic.com",
    "description": "Extracted from PDF...",
    "detailed_description": "Full details...",
    "confidence_score": 0.85
  },
  "complaint": {
    "id": 2,
    "complaint_id": "COMP-20240101-xyz98765",
    ...
  }
}
```

---

### 3. Get Complaint by ID

**GET** `/complaints/{complaint_id}`

Retrieve a specific complaint by its ID.

#### Response (200 OK)
```json
{
  "id": 1,
  "complaint_id": "COMP-20240101-abc12345",
  "complaint_type": "Product Quality",
  "product_name": "Ibuprofen 400mg",
  "customer_name": "John Doe",
  "description": "Product discoloration observed",
  "detailed_description": "...",
  "risk_level": "High",
  "risk_score": 0.68,
  "risk_reasoning": "Multiple safety indicators detected...",
  "status": "Under Review",
  "date_received": "2024-01-01T12:00:00",
  "created_at": "2024-01-01T12:00:00",
  "source": "form"
}
```

#### Error Response (404 Not Found)
```json
{
  "detail": "Complaint not found"
}
```

---

### 4. List All Complaints

**GET** `/complaints`

Retrieve a list of complaints with optional filtering.

#### Query Parameters
- `skip` (integer): Number of records to skip (default: 0)
- `limit` (integer): Number of records to return (default: 10)
- `status` (string): Filter by status (Draft, Submitted, Under Review, In Progress, Resolved, Closed)
- `risk_level` (string): Filter by risk level (Critical, High, Medium, Low)

#### Example Request
```
GET /complaints?skip=0&limit=10&status=Under Review&risk_level=High
```

#### Response (200 OK)
```json
{
  "total": 25,
  "page": 1,
  "page_size": 10,
  "complaints": [
    {
      "id": 1,
      "complaint_id": "COMP-20240101-abc12345",
      "product_name": "Ibuprofen 400mg",
      "customer_name": "John Doe",
      "risk_level": "High",
      "status": "Under Review",
      ...
    },
    ...
  ]
}
```

---

### 5. Update Complaint

**PUT** `/complaints/{complaint_id}`

Update complaint information and status.

#### Request Body
```json
{
  "status": "In Progress",
  "assigned_to": "Dr. Smith",
  "findings": "Investigation findings...",
  "description": "Updated description"
}
```

#### Response (200 OK)
```json
{
  "id": 1,
  "complaint_id": "COMP-20240101-abc12345",
  "status": "In Progress",
  "assigned_to": "Dr. Smith",
  "findings": "Investigation findings...",
  ...
}
```

---

### 6. Run AI Risk Assessment

**POST** `/complaints/{complaint_id}/assess-risk`

Execute AI-powered risk assessment on a complaint using LangGraph and Groq.

#### Response (200 OK)
```json
{
  "complaint_id": "COMP-20240101-abc12345",
  "risk_level": "High",
  "risk_score": 0.78,
  "reasoning": "Assessment shows multiple concerns. The complaint mentions patient safety issues combined with batch-level impact indicators, suggesting elevated risk requiring immediate escalation.",
  "key_concerns": [
    "Patient safety mentioned",
    "Potential batch contamination",
    "Multiple units affected",
    "Adverse event report"
  ],
  "recommendations": [
    "Immediate escalation to safety committee",
    "Initiate batch recall evaluation",
    "Conduct root cause analysis",
    "Notify regulatory bodies if required",
    "Implement CAPA procedure"
  ]
}
```

#### Error Response
```json
{
  "detail": "Risk assessment failed"
}
```

---

### 7. Get Audit Log

**GET** `/complaints/{complaint_id}/audit-log`

Retrieve the audit trail for a complaint showing all modifications.

#### Response (200 OK)
```json
[
  {
    "id": 1,
    "complaint_id": "COMP-20240101-abc12345",
    "action": "COMPLAINT_CREATED",
    "changed_by": "system",
    "old_value": null,
    "new_value": "Draft",
    "timestamp": "2024-01-01T12:00:00"
  },
  {
    "id": 2,
    "complaint_id": "COMP-20240101-abc12345",
    "action": "STATUS_UPDATED",
    "changed_by": "Dr. Smith",
    "old_value": "Draft",
    "new_value": "Under Review",
    "timestamp": "2024-01-01T12:15:00"
  },
  ...
]
```

---

### 8. Delete Complaint (Soft Delete)

**DELETE** `/complaints/{complaint_id}`

Soft delete a complaint by marking it as Closed.

#### Response (200 OK)
```json
{
  "message": "Complaint closed successfully"
}
```

---

### 9. Health Check

**GET** `/health`

Check if the API is running and responsive.

#### Response (200 OK)
```json
{
  "status": "ok",
  "service": "Complaint Management System"
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid request data"
}
```

### 404 Not Found
```json
{
  "detail": "Complaint not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error occurred"
}
```

---

## Data Models

### Complaint Status
- `Draft` - Newly created, not submitted
- `Submitted` - Submitted for review
- `Under Review` - Being reviewed by QA team
- `In Progress` - Investigation in progress
- `Resolved` - Issue resolved
- `Closed` - Complaint closed

### Risk Levels
- `Critical` (75-100%) - Immediate escalation required
- `High` (50-75%) - Urgent review needed
- `Medium` (25-50%) - Standard investigation
- `Low` (0-25%) - Routine handling

### Complaint Type
- Product Quality
- Safety
- Efficacy
- Documentation
- Packaging
- Labeling
- Adverse Event
- Other

---

## Rate Limiting

Currently, no rate limiting is implemented. Production deployment should implement:
- API rate limiting (e.g., 100 requests per minute per IP)
- Request throttling for AI assessment endpoints
- Queue management for concurrent requests

---

## CORS Configuration

Currently, CORS is configured to allow all origins (`*`). For production:
- Restrict to specific frontend domain
- Implement proper CORS middleware
- Use environment-specific configurations

---

## Pagination

List endpoints support offset/limit pagination:
```
GET /complaints?skip=20&limit=10
```

Returns:
- Items 20-29
- Total count in response

---

## Filtering Examples

### Filter by High Risk Complaints Under Review
```
GET /complaints?risk_level=High&status=Under Review
```

### Get First 5 Resolved Complaints
```
GET /complaints?skip=0&limit=5&status=Resolved
```

---

## Implementation Notes for Frontend

### Using with Frontend Redux

```javascript
// Create complaint
dispatch(createComplaint(formData))
  .then((result) => {
    console.log("Complaint created:", result.complaint_id);
  })
  .catch((error) => {
    console.error("Error:", error);
  });

// Run assessment
dispatch(runRiskAssessment(complaintId))
  .then((assessment) => {
    console.log("Risk Level:", assessment.risk_level);
  });

// Update complaint
dispatch(updateComplaint({ 
  complaintId, 
  data: { status: "In Progress" } 
}));
```

---

## Example Usage

### 1. Create and Assess a Complaint

```bash
# Step 1: Create complaint
curl -X POST http://localhost:8000/api/complaints \
  -H "Content-Type: application/json" \
  -d '{
    "complaint_type": "Safety",
    "product_name": "Medication X",
    "customer_name": "Hospital Y",
    "description": "Patient adverse event"
  }'

# Response: { "complaint_id": "COMP-20240101-abc123", ... }

# Step 2: Run AI assessment
curl -X POST http://localhost:8000/api/complaints/COMP-20240101-abc123/assess-risk

# Response: { "risk_level": "Critical", "risk_score": 0.92, ... }

# Step 3: Update status
curl -X PUT http://localhost:8000/api/complaints/COMP-20240101-abc123 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "In Progress",
    "assigned_to": "Dr. Smith"
  }'
```

### 2. Upload PDF

```bash
curl -X POST http://localhost:8000/api/complaints/parse-pdf \
  -F "file=@complaint_document.pdf"
```

---

## Version

API Version: 1.0.0
Last Updated: 2024-01-01
