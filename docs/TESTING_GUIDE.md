# Testing Guide

## Overview

This guide provides comprehensive testing scenarios for the AI-Powered Pharmaceutical Complaint Management System.

## Prerequisites

- Backend running on `http://localhost:8000`
- Frontend running on `http://localhost:3000`
- Database initialized and accessible
- Groq API key configured

## Test Scenarios

### 1. Direct Form Entry Test

**Objective:** Test complaint submission via direct form entry

**Steps:**
1. Navigate to http://localhost:3000
2. Click "New Complaint" button
3. Select "Direct Entry" tab
4. Fill in all required fields:
   - Complaint Type: "Safety"
   - Product Name: "Aspirin 325mg"
   - Customer Name: "Test Hospital"
   - Description: "Patient reported adverse reaction"
5. Click "Submit Complaint"

**Expected Results:**
- Success notification appears
- Complaint ID generated (COMP-YYYY-XXXXX format)
- Complaint appears in dashboard list
- AI Assessment tab shows risk evaluation

### 2. PDF Upload Test

**Objective:** Test PDF parsing and complaint extraction

**Steps:**
1. From "New Complaint" form, select "PDF Upload" tab
2. Click "Select PDF" and choose a complaint PDF
3. Wait for parsing to complete
4. Review extracted data
5. Click "Submit"

**Expected Results:**
- PDF is parsed successfully
- Data is extracted and displayed
- Fields are auto-populated where possible
- AI assessment runs automatically

### 3. AI Risk Assessment Test

**Objective:** Test AI-powered risk classification

**Steps:**
1. Create a complaint with various severities
2. Navigate to complaint detail page
3. Click "View AI Assessment"
4. Observe risk level and reasoning

**Test Cases:**

#### Critical Risk
- Description: "Patient died after taking medication"
- Expected Risk: Critical (>80 score)

#### High Risk
- Description: "Multiple patients hospitalized with allergic reactions"
- Expected Risk: High (60-80 score)

#### Medium Risk
- Description: "Tablets found with color variation"
- Expected Risk: Medium (40-60 score)

#### Low Risk
- Description: "Minor packaging issue, product unaffected"
- Expected Risk: Low (<40 score)

### 4. Dashboard Analytics Test

**Objective:** Test dashboard statistics and charts

**Steps:**
1. Create at least 5 different complaints
2. Navigate to Dashboard
3. Verify statistics:
   - Total Complaints
   - Open Complaints
   - Resolved Complaints
   - Risk Distribution

**Expected Results:**
- Statistics update accurately
- Charts display correct data
- Risk distribution shows breakdown
- Status distribution shows breakdown

### 5. Complaint Search and Filter Test

**Objective:** Test filtering and search functionality

**Steps:**
1. Create multiple complaints with different types
2. Use search box to find by:
   - Product name
   - Complaint ID
   - Customer name
3. Use filter buttons to filter by:
   - Complaint type
   - Status
   - Risk level

**Expected Results:**
- Search returns accurate results
- Filters work correctly in combination
- Results update in real-time

### 6. Edit and Update Test

**Objective:** Test complaint editing and status updates

**Steps:**
1. Click on a complaint to open detail view
2. Click "Edit" button
3. Change status from "Open" to "Under Investigation"
4. Add investigation findings
5. Save changes

**Expected Results:**
- Changes are saved to database
- Status is updated immediately
- Audit trail shows update timestamp
- Update appears in dashboard

### 7. PDF Processing with Extracted Text

**Objective:** Test PDF extraction accuracy

**Test PDF Content:**
```
COMPLAINT REPORT
Product: Ciprofloxacin 500mg
Batch: CP-2024-033
Issue: Tablets discolored and crumbling
Impact: Patient received ineffective medication
```

**Expected Results:**
- Product name extracted correctly
- Batch number identified
- Key issues recognized
- Risk level assessed appropriately

### 8. API Health Check Test

**Objective:** Verify backend API is running

**Command:**
```bash
curl -X GET http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "ok",
  "service": "Complaint Management System",
  "timestamp": "2024-01-20T10:30:00"
}
```

### 9. API Complaint Creation Test

**Objective:** Test API directly

**Command:**
```bash
curl -X POST http://localhost:8000/api/complaints \
  -H "Content-Type: application/json" \
  -d '{
    "complaint_type": "Safety",
    "product_name": "Test Drug",
    "customer_name": "Test Hospital",
    "description": "Test complaint via API"
  }'
```

**Expected Response:**
```json
{
  "status": "success",
  "message": "Complaint created successfully",
  "data": {
    "complaint_id": "COMP-2024-XXXXX",
    "status": "Open",
    "created_at": "..."
  }
}
```

### 10. Risk Assessment API Test

**Objective:** Test AI assessment endpoint

**Command:**
```bash
curl -X POST http://localhost:8000/api/assessment/risk \
  -H "Content-Type: application/json" \
  -d '{
    "complaint_type": "Safety",
    "product_name": "Aspirin",
    "description": "Patient experienced severe allergic reaction resulting in hospitalization"
  }'
```

**Expected Response:**
```json
{
  "status": "success",
  "data": {
    "risk_level": "High",
    "confidence_score": 82.5,
    "reasoning": ["..."],
    "recommended_actions": ["..."]
  }
}
```

## Performance Testing

### Load Test

**Objective:** Test system under load

**Steps:**
1. Create 50+ complaints rapidly
2. Measure response times
3. Check database performance

**Expected Metrics:**
- Complaint creation: <2 seconds
- List retrieval: <1 second
- Risk assessment: <5 seconds
- No database connection errors

### Stress Test

**Objective:** Test system stability

**Steps:**
1. Run concurrent requests (10+ simultaneous)
2. Monitor system resources
3. Verify no data corruption

**Expected Results:**
- All requests complete successfully
- No race conditions
- Data integrity maintained

## Error Handling Tests

### Test Missing Required Fields

**Steps:**
1. Submit complaint without description
2. Expected: Validation error message

### Test Invalid Email

**Steps:**
1. Enter invalid email: "notanemail"
2. Expected: Email validation error

### Test Large File Upload

**Steps:**
1. Try uploading PDF > 50MB
2. Expected: File size error message

### Test Network Error

**Steps:**
1. Stop backend server
2. Try creating complaint
3. Expected: Connection error message

## Automation Testing (Optional)

### Selenium/Cypress Tests

```javascript
// Example Cypress test
describe('Complaint Management', () => {
  it('creates a new complaint', () => {
    cy.visit('http://localhost:3000');
    cy.contains('New Complaint').click();
    cy.get('[name="product_name"]').type('Aspirin');
    cy.get('[name="description"]').type('Test complaint');
    cy.contains('Submit').click();
    cy.contains('Success').should('be.visible');
  });
});
```

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| "Connection refused" | Ensure backend is running on 8000 |
| "PDF parsing fails" | Check file is valid PDF, < 50MB |
| "AI assessment timeout" | Verify Groq API key is valid |
| "Database error" | Check MySQL connection in .env |

## Test Data

Use sample complaints from `backend/utils/sample_data.py` for testing.

### Import Sample Data

```bash
# From backend directory
python -c "from utils.sample_data import SAMPLE_COMPLAINTS; print(SAMPLE_COMPLAINTS)"
```

## Success Criteria

- ✅ All 10 test scenarios pass
- ✅ No database errors
- ✅ All validations work correctly
- ✅ Error messages are clear
- ✅ Performance meets expectations
- ✅ UI is responsive

## Next Steps

After testing:
1. Document any issues found
2. Create bug report if needed
3. Deploy to staging environment
4. Conduct user acceptance testing
5. Deploy to production

---

**Testing Status:** ✅ Ready for full testing cycle
