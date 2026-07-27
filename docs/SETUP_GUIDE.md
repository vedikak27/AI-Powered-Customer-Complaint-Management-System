# Complete Setup Guide - Pharmaceutical Complaint Management System

## System Overview

This is an AI-powered complaint management system designed for pharmaceutical manufacturing industries. It features:

- **Backend**: FastAPI + Python with LangGraph AI agent
- **Frontend**: React 18 + Redux for state management
- **Database**: MySQL with SQLAlchemy ORM
- **AI Engine**: Groq API with gemma2-9b-it model for risk assessment
- **Input Methods**: Direct form submission and PDF document upload with AI parsing

---

## Prerequisites

Before starting, ensure you have installed:

1. **Python 3.10+**
   ```bash
   python --version
   ```

2. **Node.js 18+**
   ```bash
   node --version
   npm --version
   ```

3. **MySQL 8.0+**
   ```bash
   mysql --version
   ```

4. **Git**
   ```bash
   git --version
   ```

---

## Step 1: Backend Setup

### 1.1 Create Backend Environment

```bash
# Navigate to project root
cd /path/to/project

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 1.2 Install Backend Dependencies

```bash
# Navigate to backend directory
cd backend

# Install requirements
pip install -r requirements.txt
```

### 1.3 Configure Environment Variables

```bash
# Copy example env file
cp .env.example .env

# Edit .env with your configuration
nano .env
```

**Required .env variables:**

```env
# Database
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/complaint_system

# Groq API (Get from https://console.groq.com/keys)
GROQ_API_KEY=gsk_your_api_key_here

# Server
FASTAPI_ENV=development
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
```

### 1.4 Setup Database

```bash
# Create MySQL database and user
mysql -u root -p < << 'EOF'
CREATE DATABASE complaint_system;
CREATE USER 'complaint_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON complaint_system.* TO 'complaint_user'@'localhost';
FLUSH PRIVILEGES;
EOF

# Initialize database tables
python -c "from config.database import init_db; init_db()"
```

### 1.5 Start Backend Server

```bash
# From backend directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output:**
```
Uvicorn running on http://0.0.0.0:8000
INFO:     Uvicorn server process [12345] started
```

Test the server:
```bash
curl http://localhost:8000/health
# Should return: {"status": "ok", "service": "Complaint Management System"}
```

---

## Step 2: Frontend Setup

### 2.1 Navigate to Frontend

```bash
cd frontend
```

### 2.2 Install Frontend Dependencies

```bash
npm install
# or
pnpm install
# or
yarn install
```

### 2.3 Configure Environment Variables

Create `.env.local` file in frontend directory:

```env
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_ENV=development
```

### 2.4 Start Development Server

```bash
npm run dev
# or
pnpm dev
```

**Expected output:**
```
VITE v5.0.0  ready in 234 ms

➜  Local:   http://localhost:3000/
➜  press h to show help
```

Open browser to: http://localhost:3000

---

## Step 3: Verify Complete Installation

### 3.1 Test Backend API

```bash
# Create a test complaint
curl -X POST http://localhost:8000/api/complaints \
  -H "Content-Type: application/json" \
  -d '{
    "complaint_type": "Product Quality",
    "product_name": "Test Product",
    "customer_name": "John Doe",
    "description": "Test complaint"
  }'

# Expected response: Returns complaint object with complaint_id
```

### 3.2 Test Frontend

- Navigate to http://localhost:3000
- Should see the Dashboard
- Click "New Complaint" to test form
- Fill in form and submit
- Should see success notification

### 3.3 Test AI Risk Assessment

```bash
# Run risk assessment on a complaint
curl -X POST http://localhost:8000/api/complaints/COMP-20240101-abc12345/assess-risk

# Expected response: Risk assessment results with level, score, and reasoning
```

---

## Project Structure

```
complaint-management-system/
├── backend/
│   ├── app/
│   │   └── main.py                 # FastAPI application
│   ├── agents/
│   │   └── risk_assessment_agent.py # LangGraph AI agent
│   ├── config/
│   │   └── database.py             # Database configuration
│   ├── models/
│   │   └── complaint.py            # SQLAlchemy models
│   ├── schemas/
│   │   └── complaint.py            # Pydantic schemas
│   ├── services/
│   │   └── pdf_parser.py           # PDF parsing service
│   ├── requirements.txt            # Python dependencies
│   └── .env.example                # Environment template
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Layout.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── Header.jsx
│   │   │   ├── StatCard.jsx
│   │   │   ├── ComplaintTable.jsx
│   │   │   ├── PDFUpload.jsx
│   │   │   ├── RiskAssessmentPanel.jsx
│   │   │   └── Toast/
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx
│   │   │   ├── ComplaintForm.jsx
│   │   │   └── ComplaintDetail.jsx
│   │   ├── redux/
│   │   │   ├── store.js
│   │   │   └── slices/
│   │   ├── styles/
│   │   │   └── globals.css
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   └── .env.local
│
└── docs/
    ├── SETUP_GUIDE.md
    ├── DATABASE_SETUP.md
    ├── GROQ_API_SETUP.md
    ├── API_DOCUMENTATION.md
    └── ARCHITECTURE.md
```

---

## Troubleshooting

### Backend Issues

**Error: "ModuleNotFoundError: No module named 'fastapi'"**
```bash
# Solution: Activate virtual environment and install requirements
source venv/bin/activate
pip install -r requirements.txt
```

**Error: "Can't connect to MySQL server"**
```bash
# Solution: Verify MySQL is running and connection string is correct
mysql -u root -p  # Test MySQL connection

# Check .env DATABASE_URL format:
# mysql+pymysql://user:password@host:port/dbname
```

**Error: "GROQ_API_KEY not set"**
```bash
# Solution: 
# 1. Generate key at https://console.groq.com/keys
# 2. Add to .env: GROQ_API_KEY=gsk_xxxx
# 3. Restart FastAPI server
```

### Frontend Issues

**Error: "Cannot find module 'redux'"**
```bash
# Solution: Reinstall dependencies
rm -rf node_modules package-lock.json
npm install
```

**Error: "Vite plugin not found"**
```bash
# Solution: Install React plugin for Vite
npm install @vitejs/plugin-react
```

**API not connecting**
```bash
# Check if backend is running: curl http://localhost:8000/health
# Verify REACT_APP_API_URL in .env.local
# Check browser console for CORS errors
```

### Database Issues

**Error: "Access denied for user"**
```bash
# Solution: Verify MySQL user permissions
mysql -u root -p
SHOW GRANTS FOR 'complaint_user'@'localhost';
```

**Error: "Table already exists"**
```bash
# Solution: Drop and recreate database
DROP DATABASE complaint_system;
CREATE DATABASE complaint_system;
# Then run init_db() again
```

---

## Running Tests

### Backend

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest backend/tests/
```

### Frontend

```bash
# Run ESLint
npm run lint

# Run tests (if configured)
npm test
```

---

## Production Deployment

### Backend Deployment

```bash
# Build for production
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app --bind 0.0.0.0:8000

# Or use Docker
docker build -t complaint-backend -f Dockerfile.backend .
docker run -d -p 8000:8000 complaint-backend
```

### Frontend Deployment

```bash
# Build for production
npm run build

# Output will be in dist/ directory
# Deploy to Vercel, Netlify, or any static hosting

# Or use Docker
docker build -t complaint-frontend -f Dockerfile.frontend .
docker run -d -p 3000:3000 complaint-frontend
```

---

## Next Steps

1. Review API documentation in `docs/API_DOCUMENTATION.md`
2. Understand the database schema in `docs/DATABASE_SETUP.md`
3. Learn about Groq integration in `docs/GROQ_API_SETUP.md`
4. Review architecture in `docs/ARCHITECTURE.md`
5. Run the demo video to understand the workflow

---

## Support and Resources

- **Groq Documentation**: https://console.groq.com/docs
- **FastAPI**: https://fastapi.tiangolo.com/
- **React Documentation**: https://react.dev
- **Redux**: https://redux.js.org/
- **Tailwind CSS**: https://tailwindcss.com/

---

## License

This project is proprietary software for pharmaceutical industry use only.
