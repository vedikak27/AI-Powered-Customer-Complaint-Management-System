# Getting Started with CompliAI

## Welcome to the AI-Powered Pharmaceutical Complaint Management System!

This document will get you up and running in **15 minutes**.

---

## Quick Overview

CompliAI is a complete solution for managing customer complaints in pharmaceutical manufacturing with AI-powered risk assessment. It includes:

- **Frontend:** Modern React dashboard
- **Backend:** FastAPI with LangGraph AI
- **Database:** MySQL with audit trail
- **AI Engine:** Groq-powered risk classification

---

## Prerequisites

Before you start, ensure you have:

1. **Python 3.10+** - Check: `python --version`
2. **Node.js 18+** - Check: `node --version`
3. **MySQL 8.0+** - Check: `mysql --version`
4. **Groq API Key** - Get free at: https://console.groq.com/keys

---

## 5-Step Setup

### Step 1: Backend Setup (5 minutes)

```bash
# Navigate to project
cd /path/to/project

# Create Python virtual environment
python -m venv venv

# Activate it (macOS/Linux)
source venv/bin/activate
# OR Windows
# venv\Scripts\activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env:
# - Set DATABASE_URL: mysql+pymysql://user:pass@localhost/complaint_system
# - Set GROQ_API_KEY: Your key from https://console.groq.com/keys
nano .env

# Start backend
uvicorn app.main:app --reload
```

✅ You should see: `Uvicorn running on http://0.0.0.0:8000`

### Step 2: Database Setup (3 minutes)

```bash
# In a NEW terminal, create database
mysql -u root -p << 'EOL'
CREATE DATABASE complaint_system;
CREATE USER 'complaint_user'@'localhost' IDENTIFIED BY 'password123';
GRANT ALL PRIVILEGES ON complaint_system.* TO 'complaint_user'@'localhost';
FLUSH PRIVILEGES;
EOL

# Initialize tables (from backend directory with venv activated)
python -c "from config.database import init_db; init_db()"
```

✅ Database is now initialized

### Step 3: Frontend Setup (5 minutes)

```bash
# In ANOTHER new terminal
cd frontend
npm install

# Start frontend dev server
npm run dev
```

✅ You should see: `Local: http://localhost:3000/`

### Step 4: Verify Everything Works

```bash
# Test backend health
curl http://localhost:8000/health

# Should return:
# {"status": "ok", "service": "Complaint Management System"}
```

### Step 5: Open Application

- Open browser: **http://localhost:3000**
- You should see the CompliAI Dashboard! 🎉

---

## First Test: Create a Complaint

1. Click **"+ New Complaint"** button (top right)
2. Click **"Direct Entry"** tab
3. Fill in the form:
   - Complaint Type: `Safety`
   - Product Name: `Test Medication`
   - Customer Name: `Test Hospital`
   - Description: `Test complaint for demonstration`
4. Click **"Submit Complaint"**
5. You should see a success message!
6. Click **"AI Assessment"** tab
7. Watch as the system runs AI risk assessment

---

## What Happened?

```
You submitted data
    ↓
Frontend sent to Backend API
    ↓
Backend stored in MySQL database
    ↓
AI Agent extracted safety indicators
    ↓
Sent to Groq AI for risk assessment
    ↓
Result displayed in frontend
```

**All in ~3 seconds! ⚡**

---

## Next: Full Demo

For a comprehensive walkthrough of all features:

```bash
cat docs/DEMO_GUIDE.md
```

---

## Troubleshooting

### "Connection refused" on port 8000
- Check if backend is running
- `curl http://localhost:8000/health`
- If not, restart: `uvicorn app.main:app --reload`

### "Cannot connect to database"
- Verify MySQL is running: `mysql -u root -p`
- Check DATABASE_URL in backend/.env
- Make sure complaint_system database exists

### "GROQ_API_KEY not set"
- Get key at: https://console.groq.com/keys
- Add to backend/.env: `GROQ_API_KEY=gsk_xxxxx`
- Restart backend server

### Frontend not loading
- Check: http://localhost:3000
- If error, run: `npm run dev` in frontend directory

---

## Key Features to Try

1. **Create Complaint** → Submit form → See in dashboard
2. **Upload PDF** → Auto-extracts data → AI assessment
3. **Dashboard** → View analytics and charts
4. **Edit Complaint** → Change status and add findings
5. **View Risk Assessment** → See AI reasoning

---

## Important Files

| File | Purpose |
|------|---------|
| `/backend/app/main.py` | API endpoints |
| `/backend/agents/risk_assessment_agent.py` | AI logic |
| `/frontend/pages/Dashboard.jsx` | Main UI |
| `/backend/.env.example` | Config template |
| `/docs/API_DOCUMENTATION.md` | API reference |

---

## Documentation

For detailed information:

- 📖 **Setup Guide**: `docs/SETUP_GUIDE.md`
- 🔌 **API Reference**: `docs/API_DOCUMENTATION.md`
- 🏗️ **Architecture**: `docs/ARCHITECTURE.md`
- 📊 **Demo Guide**: `docs/DEMO_GUIDE.md`
- 🗄️ **Database**: `docs/DATABASE_SETUP.md`

---

## Next Steps

1. ✅ Complete this setup
2. ✅ Create a test complaint
3. 📖 Read `docs/DEMO_GUIDE.md`
4. 🔧 Customize for your products
5. 🚀 Deploy to production

---

## Support

All questions answered in documentation. Start with:

- **Setup issues?** → `docs/SETUP_GUIDE.md`
- **API questions?** → `docs/API_DOCUMENTATION.md`
- **How it works?** → `docs/ARCHITECTURE.md`
- **Groq config?** → `docs/GROQ_API_SETUP.md`

---

## Ready to Go! 🚀

You now have:
- ✅ Backend API running
- ✅ Frontend dashboard running
- ✅ Database initialized
- ✅ AI engine configured

**Next:** Open http://localhost:3000 and start using CompliAI!

For comprehensive walkthrough, see `docs/DEMO_GUIDE.md`

Happy complaining management! 😊

---

**Questions?** Check the docs in `/docs/` - everything is documented!
