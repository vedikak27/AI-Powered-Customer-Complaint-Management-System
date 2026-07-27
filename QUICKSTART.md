# 🚀 CompliAI - Quick Start Guide

## System Overview

CompliAI is a production-ready AI-powered Pharmaceutical Complaint Management System with:
- React frontend with Redux state management
- FastAPI backend with LangGraph AI orchestration
- MySQL database with audit trails
- Groq-powered risk classification AI
- PDF document parsing for complaint extraction

**Setup Time:** 15-20 minutes | **Live Time:** 5 minutes

---

## Prerequisites

Ensure you have installed:

```bash
# Python 3.10 or higher
python --version

# Node.js 18 or higher  
node --version

# MySQL 8.0 or higher
mysql --version
```

---

## Step 1: Get Groq API Key (2 minutes)

1. Visit: https://console.groq.com/keys
2. Sign up or log in
3. Create new API key
4. Copy the key (keep it safe)

---

## Step 2: Backend Setup (5 minutes)

### 2.1 Configure Environment

```bash
cd backend

# Create .env file from template
cp .env.example .env

# Edit .env with your credentials
# DATABASE_URL=mysql+pymysql://root:password@localhost:3306/complaint_system
# GROQ_API_KEY=<your_groq_api_key>

# On macOS/Linux:
nano .env

# On Windows (use Notepad or your editor):
# notepad .env
```

### 2.2 Install Python Dependencies

```bash
# Create virtual environment (if not exists)
python -m venv venv

# Activate it
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 2.3 Start Backend Server

```bash
# Still in backend directory with venv active
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

✅ You should see:
```
Uvicorn running on http://0.0.0.0:8000
Application startup complete
```

Test the health endpoint:
```bash
curl http://localhost:8000/health
# Should return: {"status":"OK","message":"Pharmaceutical Complaint Management System is running"}
```

---

## Step 3: Frontend Setup (5 minutes)

### 3.1 Install Dependencies

```bash
# In NEW terminal, navigate to frontend
cd frontend

# Install Node dependencies
npm install
```

### 3.2 Start Frontend Dev Server

```bash
# Still in frontend directory
npm run dev
```

✅ You should see:
```
  VITE v5.0.0 ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

Open browser to: **http://localhost:5173**

---

## Step 4: Database Setup (3 minutes)

The database initializes automatically on backend startup, but you can manually verify:

```bash
# In ANOTHER new terminal
# Connect to MySQL
mysql -u root -p

# Inside MySQL:
SHOW DATABASES;
USE complaint_system;
SHOW TABLES;
DESCRIBE complaints;
```

---

## Step 5: Verify Everything Works

### Test 1: Access Frontend
- Go to: http://localhost:5173
- You should see the CompliAI Dashboard
- Verify: Sidebar, Header, Statistics cards visible

### Test 2: Create Test Complaint
1. Click "New Complaint" in sidebar
2. Fill in form:
   - **Product Name**: Aspirin 500mg
   - **Batch Number**: BAT-2024-001
   - **Complaint Type**: Product Quality
   - **Description**: Tablets have unusual color variation
   - **Customer Name**: John Doe
   - **Email**: john@pharma.com
3. Click "Analyze with AI"
4. Wait 2-5 seconds for Groq AI risk assessment
5. See Risk Assessment Panel with:
   - Risk Level (Critical/High/Medium/Low)
   - Risk Score
   - Reasoning
   - Recommendations

### Test 3: Try PDF Upload
1. Go to New Complaint page
2. Create a test PDF with complaint info (any PDF works for demo)
3. Drag-drop PDF into upload zone
4. System extracts text and pre-fills form
5. Click "Analyze with AI"

### Test 4: View Dashboard
- Check stats cards showing complaint counts
- Verify complaints appear in table with risk badges
- Test filtering by risk level

---

## Terminal Setup Reference

For easy management, keep 3 terminals open:

### Terminal 1: Backend
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app.main:app --reload
```

### Terminal 2: Frontend  
```bash
cd frontend
npm run dev
```

### Terminal 3: MySQL (optional, for debugging)
```bash
mysql -u root -p
USE complaint_system;
SELECT * FROM complaints;
```

---

## Troubleshooting

### Issue: "GROQ_API_KEY not set"
**Fix:** 
```bash
# In backend/.env, ensure:
GROQ_API_KEY=your_actual_key_here
# Save file and restart backend with: uvicorn app.main:app --reload
```

### Issue: "Connection refused" on database
**Fix:** 
```bash
# Verify MySQL is running:
mysql -u root -p -e "SELECT 1"

# If not running, restart MySQL:
# macOS: brew services restart mysql-community-server
# Linux: sudo systemctl restart mysql
# Windows: Services > MySQL > Start
```

### Issue: "Port already in use" (8000 or 5173)
**Fix:** Kill existing process or use different port:
```bash
# Kill process on port 8000 (macOS/Linux):
lsof -ti:8000 | xargs kill -9

# Use different port:
uvicorn app.main:app --reload --port 8001
```

### Issue: "ModuleNotFoundError" in backend
**Fix:** 
```bash
# Ensure venv is activated and requirements installed:
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: npm dependencies fail
**Fix:** 
```bash
# Clear cache and reinstall:
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

---

## What's Next?

### Demo Workflow (10 minutes)
Follow the demo guide for comprehensive walkthrough:
```bash
# See: docs/DEMO_GUIDE.md
```

### Customize for Your Pharmaceutical Company
1. Update complaint types in `ComplaintForm.jsx`
2. Customize AI prompts in `risk_assessment_agent.py`
3. Add your product list to database
4. Configure your company branding

### Deploy to Production
```bash
# See: docs/DEPLOYMENT_GUIDE.md (coming soon)
# Or use Docker:
docker-compose up -d
```

### Add More AI Features
- Completeness Checker
- Duplicate Detection
- Root Cause Analysis
- CAPA Recommendations
- Auto-generated Summaries

See: `docs/EXTENSION_GUIDE.md`

---

## Architecture Overview

```
Frontend (React + Redux)
    ↓ API Calls (Axios)
FastAPI Backend
    ├─ PDF Parser (PyPDF2)
    ├─ LangGraph Agent
    │   └─ Groq LLM (gemma2-9b-it)
    └─ Database Layer (SQLAlchemy)
        ↓
    MySQL Database
```

---

## Key Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/complaints` | Create complaint |
| POST | `/complaints/parse-pdf` | Upload & parse PDF |
| GET | `/complaints` | List complaints |
| GET | `/complaints/{id}` | Get complaint detail |
| PUT | `/complaints/{id}` | Update complaint |
| POST | `/complaints/{id}/assess-risk` | Run AI assessment |
| DELETE | `/complaints/{id}` | Close complaint |
| GET | `/health` | Health check |

---

## Environment Variables

### Backend (.env)
```
DATABASE_URL=mysql+pymysql://user:pass@localhost/complaint_system
GROQ_API_KEY=your_groq_key
FASTAPI_ENV=development
DEBUG=True
SERVER_PORT=8000
```

### Frontend (.env - if needed)
```
VITE_API_URL=http://localhost:8000
```

---

## Support & Documentation

- **API Reference**: See `docs/API_DOCUMENTATION.md`
- **Database Schema**: See `docs/DATABASE_SETUP.md`
- **Groq Setup**: See `docs/GROQ_API_SETUP.md`
- **Demo Walkthrough**: See `docs/DEMO_GUIDE.md`
- **Implementation Details**: See `IMPLEMENTATION_SUMMARY.md`

---

## Performance Expectations

- **API Response**: 50-100ms (database queries)
- **AI Assessment**: 2-5s (Groq inference)
- **PDF Parsing**: 1-3s (depends on file size)
- **Dashboard Load**: 200-500ms
- **Dashboard Charts**: Smooth with 1000+ records

---

## Production Deployment Checklist

Before deploying to production:

- [ ] Set `FASTAPI_ENV=production`
- [ ] Set `DEBUG=False`
- [ ] Configure MySQL with proper backups
- [ ] Set up HTTPS/SSL certificates
- [ ] Configure proper CORS origins
- [ ] Add authentication/authorization
- [ ] Set up monitoring and logging
- [ ] Configure rate limiting
- [ ] Run security audit
- [ ] Load test with realistic data

---

## File Structure

```
/
├── backend/              # Python FastAPI backend
│   ├── app/main.py      # FastAPI entry point
│   ├── agents/          # LangGraph AI agent
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── services/        # PDF parser, etc
│   └── config/          # Database config
├── frontend/            # React frontend
│   ├── src/
│   │   ├── pages/       # Page components
│   │   ├── components/  # Reusable components
│   │   ├── redux/       # State management
│   │   └── utils/       # Helper functions
│   └── index.html
├── docs/               # Documentation
└── README.md           # Project overview
```

---

## Troubleshooting Checklist

✓ Python 3.10+ installed  
✓ Node.js 18+ installed  
✓ MySQL 8.0+ running  
✓ Groq API key obtained  
✓ .env file configured  
✓ pip dependencies installed  
✓ npm dependencies installed  
✓ Backend starts without errors  
✓ Frontend starts without errors  
✓ Can create complaints via form  
✓ PDF upload works  
✓ AI assessment runs (2-5s wait)  
✓ Dashboard displays data  

---

**Ready to build? Start with Step 1 above! 🎉**

For detailed setup information, see `GETTING_STARTED.md`  
For API details, see `docs/API_DOCUMENTATION.md`  
For demo walkthrough, see `docs/DEMO_GUIDE.md`
