# API Testing Guide

Complete guide for testing all backend API endpoints

## Prerequisites

- Backend running: `uvicorn app.main:app --reload`
- API available at: `http://localhost:8000`
- Test client: `curl`, `Postman`, or `python requests`

---

## Quick Health Check

```bash
curl http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "OK",
  "message": "Pharmaceutical Complaint Management System is running"
}
```

---

## 1. Create Complaint (Form Entry)

**Endpoint:** `POST /api/complaints`

**Request:**
```bash
curl -X POST http://localhost:8000/api/complaints \
  -H "Content-Type: application/json" \
  -d '{
    "complaint_type": "Product Safety Issue",
    "product_name": "Aspirin 500mg",
    "batch_lot_number": "LOT-2024-001",
    "customer_name": "John Doe",
    "customer_email": "john@example.com",
    "customer_phone": "+1-555-0123",
    "customer_location": "Boston, MA",
    "description": "Patient reported adverse reaction",
    "detailed_description": "Patient took medication and experienced severe nausea within 30 minutes. Symptoms lasted 2 hours.",
    "issue_location": "Gastrointestinal"
  }'
```

**Expected Response:**
```json
{
  "id": 1,
  "complaint_id": "COMP-abc12345",
  "product_name": "Aspirin 500mg",
  "batch_lot_number": "LOT-2024-001",
  "risk_level": "Medium",
  "status": "Submitted",
  "created_at": "2024-03-15T10:30:00Z"
}
```

**Response Codes:**
- `200 OK` - Complaint created successfully
- `422 Unprocessable Entity` - Invalid data
- `500 Internal Server Error` - Server error

---

## 2. Get All Complaints

**Endpoint:** `GET /api/complaints`

**Request with Pagination:**
```bash
curl "http://localhost:8000/api/complaints?page=1&page_size=10"
```

**Request with Filters:**
```bash
curl "http://localhost:8000/api/complaints?risk_level=High&status=Submitted"
```

**Query Parameters:**
- `page` (int, default=1) - Page number
- `page_size` (int, default=10) - Records per page
- `risk_level` (string, optional) - Filter by risk level: Critical, High, Medium, Low
- `status` (string, optional) - Filter by status: Submitted, Under Review, In Progress, Resolved, Closed
- `complaint_type` (string, optional) - Filter by type

**Expected Response:**
```json
{
  "total": 8,
  "page": 1,
  "page_size": 10,
  "complaints": [
    {
      "id": 1,
      "complaint_id": "COMP-abc12345",
      "product_name": "Aspirin 500mg",
      "batch_lot_number": "LOT-2024-001",
      "complaint_type": "Product Safety Issue",
      "risk_level": "High",
      "risk_score": 0.72,
      "status": "Submitted",
      "created_at": "2024-03-15T10:30:00Z"
    }
  ]
}
```

---

## 3. Get Single Complaint

**Endpoint:** `GET /api/complaints/{complaint_id}`

**Request:**
```bash
curl http://localhost:8000/api/complaints/1
```

**Expected Response:**
```json
{
  "id": 1,
  "complaint_id": "COMP-abc12345",
  "complaint_type": "Product Safety Issue",
  "product_name": "Aspirin 500mg",
  "batch_lot_number": "LOT-2024-001",
  "customer_name": "John Doe",
  "customer_email": "john@example.com",
  "customer_phone": "+1-555-0123",
  "customer_location": "Boston, MA",
  "description": "Patient reported adverse reaction",
  "detailed_description": "Patient took medication and experienced severe nausea within 30 minutes.",
  "issue_location": "Gastrointestinal",
  "risk_level": "High",
  "risk_score": 0.72,
  "risk_reasoning": "Complaint involves patient harm...",
  "status": "Submitted",
  "created_at": "2024-03-15T10:30:00Z",
  "updated_at": "2024-03-15T10:30:00Z"
}
```

---

## 4. Update Complaint

**Endpoint:** `PUT /api/complaints/{complaint_id}`

**Request:**
```bash
curl -X PUT http://localhost:8000/api/complaints/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "Under Review",
    "assigned_to": "Dr. Smith",
    "findings": "Initial investigation shows no batch-level issue"
  }'
```

**Expected Response:**
```json
{
  "id": 1,
  "complaint_id": "COMP-abc12345",
  "status": "Under Review",
  "assigned_to": "Dr. Smith",
  "findings": "Initial investigation shows no batch-level issue",
  "updated_at": "2024-03-15T11:00:00Z"
}
```

---

## 5. Run Risk Assessment

**Endpoint:** `POST /api/complaints/{complaint_id}/assess-risk`

**Request:**
```bash
curl -X POST http://localhost:8000/api/complaints/1/assess-risk
```

**Expected Response:**
```json
{
  "risk_level": "High",
  "risk_score": 0.72,
  "reasoning": "This complaint involves a potential adverse drug reaction with documented symptoms...",
  "key_concerns": [
    "Potential adverse drug reaction (ADR)",
    "Patient sought emergency guidance",
    "Symptoms consistent with drug toxicity"
  ],
  "recommendations": [
    "Immediate batch hold pending investigation",
    "Notify Quality Assurance department",
    "File MedWatch report to FDA"
  ]
}
```

---

## 6. Upload and Parse PDF

**Endpoint:** `POST /api/complaints/parse-pdf`

**Request:**
```bash
curl -X POST http://localhost:8000/api/complaints/parse-pdf \
  -F "file=@complaint.pdf"
```

**Expected Response:**
```json
{
  "status": "success",
  "extracted_data": {
    "product_name": "Omeprazole 20mg Capsules",
    "batch_lot_number": "LOT-2024-03-001",
    "customer_name": "Sarah Johnson",
    "description": "Patient reported severe nausea and vomiting",
    "detailed_description": "Patient took capsule, symptoms began within 30 minutes...",
    "confidence": 0.85
  },
  "message": "PDF parsed successfully"
}
```

---

## 7. Get Audit Log

**Endpoint:** `GET /api/complaints/{complaint_id}/audit-log`

**Request:**
```bash
curl http://localhost:8000/api/complaints/1/audit-log
```

**Expected Response:**
```json
{
  "complaint_id": "COMP-abc12345",
  "audit_logs": [
    {
      "id": 1,
      "action": "Created",
      "changed_by": "system",
      "old_value": null,
      "new_value": {"complaint_type": "Product Safety Issue"},
      "timestamp": "2024-03-15T10:30:00Z"
    },
    {
      "id": 2,
      "action": "Updated",
      "changed_by": "Dr. Smith",
      "old_value": {"status": "Submitted"},
      "new_value": {"status": "Under Review"},
      "timestamp": "2024-03-15T11:00:00Z"
    }
  ]
}
```

---

## 8. Delete/Close Complaint

**Endpoint:** `DELETE /api/complaints/{complaint_id}`

**Request:**
```bash
curl -X DELETE http://localhost:8000/api/complaints/1
```

**Expected Response:**
```json
{
  "message": "Complaint closed successfully",
  "complaint_id": "COMP-abc12345",
  "status": "Closed"
}
```

**Note:** This performs a soft delete (sets status to "Closed")

---

## Testing Workflows

### Workflow 1: Complete Complaint Lifecycle

1. **Create complaint**
   ```bash
   POST /api/complaints
   ```

2. **Get complaint details**
   ```bash
   GET /api/complaints/{id}
   ```

3. **Run AI assessment**
   ```bash
   POST /api/complaints/{id}/assess-risk
   ```

4. **Update status**
   ```bash
   PUT /api/complaints/{id}
   ```

5. **View audit trail**
   ```bash
   GET /api/complaints/{id}/audit-log
   ```

6. **Close complaint**
   ```bash
   DELETE /api/complaints/{id}
   ```

### Workflow 2: PDF Upload Processing

1. **Create test PDF** with complaint information
2. **Upload PDF**
   ```bash
   POST /api/complaints/parse-pdf
   ```
3. **Verify extracted data**
4. **Create complaint** from extracted data
5. **Run assessment** on created complaint

---

## Python Testing Script

Save as `test_api.py`:

```python
import requests
import json
import time

BASE_URL = "http://localhost:8000/api"

def test_create_complaint():
    """Test creating a complaint"""
    print("\n1. Creating complaint...")
    
    data = {
        "complaint_type": "Product Safety Issue",
        "product_name": "Aspirin 500mg",
        "batch_lot_number": "LOT-2024-001",
        "customer_name": "John Doe",
        "customer_email": "john@example.com",
        "customer_phone": "+1-555-0123",
        "customer_location": "Boston, MA",
        "description": "Patient reported adverse reaction",
        "detailed_description": "Severe nausea within 30 minutes of taking medication"
    }
    
    response = requests.post(f"{BASE_URL}/complaints", json=data)
    print(f"Status: {response.status_code}")
    complaint = response.json()
    print(f"Created: {complaint['complaint_id']}")
    return complaint['id']

def test_get_complaints():
    """Test getting all complaints"""
    print("\n2. Getting all complaints...")
    
    response = requests.get(f"{BASE_URL}/complaints?page=1&page_size=10")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Total: {data['total']} complaints")
    print(f"Page: {data['page']} of {(data['total'] + data['page_size'] - 1) // data['page_size']}")

def test_get_single_complaint(complaint_id):
    """Test getting single complaint"""
    print(f"\n3. Getting complaint {complaint_id}...")
    
    response = requests.get(f"{BASE_URL}/complaints/{complaint_id}")
    print(f"Status: {response.status_code}")
    complaint = response.json()
    print(f"Product: {complaint['product_name']}")
    print(f"Risk Level: {complaint['risk_level']}")

def test_run_assessment(complaint_id):
    """Test running AI assessment"""
    print(f"\n4. Running AI assessment for complaint {complaint_id}...")
    
    print("Waiting for assessment... (2-5 seconds)")
    response = requests.post(f"{BASE_URL}/complaints/{complaint_id}/assess-risk")
    print(f"Status: {response.status_code}")
    assessment = response.json()
    print(f"Risk Level: {assessment['risk_level']}")
    print(f"Risk Score: {assessment['risk_score']:.2f}")
    print(f"Reasoning: {assessment['reasoning'][:100]}...")

def test_update_complaint(complaint_id):
    """Test updating complaint"""
    print(f"\n5. Updating complaint {complaint_id}...")
    
    data = {
        "status": "Under Review",
        "assigned_to": "Dr. Smith"
    }
    
    response = requests.put(f"{BASE_URL}/complaints/{complaint_id}", json=data)
    print(f"Status: {response.status_code}")
    complaint = response.json()
    print(f"New Status: {complaint['status']}")

def test_get_audit_log(complaint_id):
    """Test getting audit log"""
    print(f"\n6. Getting audit log for complaint {complaint_id}...")
    
    response = requests.get(f"{BASE_URL}/complaints/{complaint_id}/audit-log")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Audit entries: {len(data['audit_logs'])}")
    for log in data['audit_logs']:
        print(f"  - {log['action']} by {log['changed_by']} at {log['timestamp']}")

if __name__ == "__main__":
    print("=" * 60)
    print("CompliAI API Testing")
    print("=" * 60)
    
    try:
        # Run tests
        complaint_id = test_create_complaint()
        test_get_complaints()
        test_get_single_complaint(complaint_id)
        test_run_assessment(complaint_id)
        test_update_complaint(complaint_id)
        test_get_audit_log(complaint_id)
        
        print("\n" + "=" * 60)
        print("All tests completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError: {str(e)}")
        print("Make sure backend is running: uvicorn app.main:app --reload")
```

**Run the test:**
```bash
pip install requests
python test_api.py
```

---

## Postman Collection

Import this JSON into Postman:

```json
{
  "info": {
    "name": "CompliAI API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Create Complaint",
      "request": {
        "method": "POST",
        "url": {
          "raw": "http://localhost:8000/api/complaints",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8000",
          "path": ["api", "complaints"]
        },
        "header": [{"key": "Content-Type", "value": "application/json"}],
        "body": {
          "mode": "raw",
          "raw": "{\"complaint_type\":\"Product Safety Issue\",\"product_name\":\"Aspirin 500mg\"}"
        }
      }
    },
    {
      "name": "Get All Complaints",
      "request": {
        "method": "GET",
        "url": {
          "raw": "http://localhost:8000/api/complaints?page=1&page_size=10",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8000",
          "path": ["api", "complaints"],
          "query": [
            {"key": "page", "value": "1"},
            {"key": "page_size", "value": "10"}
          ]
        }
      }
    }
  ]
}
```

---

## Error Handling

### Common Errors and Solutions

**400 Bad Request**
- Check JSON syntax
- Ensure all required fields present
- Verify data types match schema

**401 Unauthorized**
- Add auth header if implemented
- Check API key is valid

**404 Not Found**
- Verify complaint ID exists
- Check endpoint URL spelling

**422 Unprocessable Entity**
- Invalid data format
- Missing required fields
- See response body for details

**500 Internal Server Error**
- Check backend logs
- Verify database connection
- Check Groq API key

---

## Performance Testing

### Load Test

```bash
# Install hey (HTTP benchmarking tool)
go install github.com/rakyll/hey@latest

# Run 100 requests with 10 concurrent
hey -n 100 -c 10 http://localhost:8000/api/complaints
```

### Expected Performance

- Get requests: < 100ms
- Create requests: < 200ms
- AI assessment: 2-5s (Groq inference)

---

## Debugging

### Check Backend Logs

Watch the terminal where backend is running:

```bash
uvicorn app.main:app --reload
```

Look for:
- Request received
- Database query
- AI agent invocation
- Response sent

### Database Verification

```bash
mysql -u root -p complaint_system

SELECT COUNT(*) FROM complaints;
SELECT * FROM complaints ORDER BY created_at DESC LIMIT 5;
```

### API Monitoring

Use browser DevTools:
1. Open http://localhost:5173
2. Press F12
3. Go to Network tab
4. Create complaint or perform action
5. Check Request/Response

---

## Next Steps

1. ✅ Test all endpoints manually with curl
2. ✅ Run Python test script for automated testing
3. ✅ Set up Postman collection for team testing
4. ✅ Verify error handling and edge cases
5. ✅ Load test with sample data
6. ✅ Monitor performance metrics

---

For issues or questions, see `QUICKSTART.md` or check backend logs.
