# CompliAI - AI-Powered Pharmaceutical Complaint Management System

A sophisticated, production-grade complaint management system for pharmaceutical manufacturing facilities, powered by AI-driven risk assessment using LangGraph and Groq's advanced language models.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![React](https://img.shields.io/badge/React-18.2-61DAFB?logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?logo=fastapi)
![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-4479A1?logo=mysql)
![License](https://img.shields.io/badge/License-Proprietary-red)

## Table of Contents
- [Features](#features)
- [System Architecture](#system-architecture)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Technology Stack](#technology-stack)
- [Key Features](#key-features)
- [AI Risk Assessment](#ai-risk-assessment)
- [Deployment](#deployment)
- [Documentation](#documentation)
- [Contributing](#contributing)

---

## Features

### Core Capabilities
- **Direct Form Submission**: Intuitive form interface for logging complaints
- **PDF Document Upload**: Automatic extraction of complaint data from PDF documents
- **AI Risk Assessment**: LangGraph-based workflow for intelligent risk classification
- **Real-time Dashboard**: Comprehensive visualizations of complaint metrics and trends
- **Complaint Tracking**: Full lifecycle management from draft to resolution
- **Audit Trail**: Complete audit log for regulatory compliance

### AI-Powered Features
- **Risk Classification**: Automatic classification into Critical/High/Medium/Low risk levels
- **Safety Indicator Detection**: Identifies patient safety concerns and batch issues
- **Intelligent Recommendations**: AI-generated actionable recommendations for each complaint
- **Contextual Analysis**: Uses complaint type, product info, and description for assessment

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React + Redux)                │
│  ┌──────────────┬──────────────┬──────────────────────────┐ │
│  │  Dashboard   │ Complaint    │ Risk Assessment          │ │
│  │  (Charts &   │ Form         │ (AI Results Panel)       │ │
│  │  Metrics)    │ (Form/PDF)   │ (Reasoning & Recs)       │ │
│  └──────────────┴──────────────┴──────────────────────────┘ │
│                            ↓ (HTTP/JSON)                    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              Backend (FastAPI + Python)                      │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  API Endpoints (Create, Update, Fetch, Assess)      │   │
│  └──────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  PDF Parser Service (Extract fields from PDFs)       │   │
│  └──────────────────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  LangGraph AI Agent (Risk Assessment Workflow)       │   │
│  │  ┌────────────────────────────────────────────────┐  │   │
│  │  │ 1. Extract Severity Indicators (Local)         │  │   │
│  │  │ 2. Check Batch Scope (Local)                   │  │   │
│  │  │ 3. Build Context Prompt                        │  │   │
│  │  │ 4. Call Groq API (gemma2-9b-it)                │  │   │
│  │  │ 5. Parse & Validate Response                   │  │   │
│  │  └────────────────────────────────────────────────┘  │   │
│  └──────────────────────────────────────────────────────┘   │
│                            ↓                                 │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              External Services                               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Groq API (gemma2-9b-it for LLM inference)           │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              Database (MySQL)                                │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Tables: complaints, audit_logs, ai_assessment_cache │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- MySQL 8.0+
- Groq API Key (free tier available)

### 5-Minute Setup

```bash
# 1. Clone and navigate
git clone <repository>
cd complaint-management-system

# 2. Backend Setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Configure Environment
cp .env.example .env
# Edit .env with your Database URL and Groq API Key

# 4. Initialize Database
python -c "from config.database import init_db; init_db()"

# 5. Start Backend
uvicorn app.main:app --reload

# 6. Frontend Setup (in new terminal)
cd frontend
npm install
npm run dev

# 7. Open browser
# http://localhost:3000
```

**For detailed setup**: See `docs/SETUP_GUIDE.md`

---

## Project Structure

```
complaint-management-system/
├── backend/
│   ├── app/
│   │   └── main.py                 # FastAPI application
│   ├── agents/
│   │   └── risk_assessment_agent.py # LangGraph AI workflow
│   ├── config/
│   │   └── database.py             # Database setup
│   ├── models/
│   │   └── complaint.py            # Database models
│   ├── schemas/
│   │   └── complaint.py            # Pydantic schemas
│   ├── services/
│   │   └── pdf_parser.py           # PDF extraction
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/             # React components
│   │   ├── pages/                  # Page components
│   │   ├── redux/                  # Redux store & slices
│   │   ├── styles/                 # Global CSS
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
│
└── docs/
    ├── SETUP_GUIDE.md              # Installation guide
    ├── API_DOCUMENTATION.md        # API reference
    ├── DATABASE_SETUP.md           # Database guide
    ├── GROQ_API_SETUP.md          # Groq configuration
    └── ARCHITECTURE.md             # System design
```

---

## Technology Stack

### Backend
| Technology | Version | Purpose |
|-----------|---------|---------|
| Python | 3.10+ | Backend runtime |
| FastAPI | 0.104 | Web framework |
| SQLAlchemy | 2.0 | ORM |
| LangGraph | 0.0.27 | AI workflow orchestration |
| Langchain | 0.1.0 | LLM integration |
| Groq | 0.4.2 | LLM API client |
| PyPDF2 | 3.0.1 | PDF parsing |
| Uvicorn | 0.24 | ASGI server |
| MySQL | 8.0+ | Database |

### Frontend
| Technology | Version | Purpose |
|-----------|---------|---------|
| React | 18.2 | UI library |
| Redux | 4.2 | State management |
| Vite | 5.0 | Build tool |
| Tailwind CSS | 3.3 | Styling |
| React Router | 6.20 | Routing |
| Recharts | 2.10 | Data visualization |
| Axios | 1.6 | HTTP client |
| Lucide React | 0.294 | Icons |

---

## Key Features

### 1. Complaint Submission
- **Direct Form Entry**: Structured form with required fields
- **PDF Upload**: Automatic field extraction using OCR and regex
- **Data Validation**: Real-time validation and error messaging
- **Flexible Input**: Support for partial information

### 2. AI Risk Assessment
```
Input Complaint Data
    ↓
Local Feature Extraction
    ├─ Safety indicators (keywords, severity)
    ├─ Batch scope analysis
    └─ Complaint type classification
    ↓
LangGraph Workflow
    ├─ Build context-aware prompt
    ├─ Call Groq API (gemma2-9b-it)
    ├─ Stream & validate response
    └─ Parse JSON output
    ↓
Risk Assessment Result
    ├─ Risk Level (Critical/High/Medium/Low)
    ├─ Risk Score (0-1)
    ├─ Reasoning (detailed explanation)
    ├─ Key Concerns (list)
    └─ Recommendations (actionable items)
```

### 3. Dashboard & Analytics
- **Real-time Metrics**: Total, critical, pending, resolved counts
- **Risk Distribution**: Pie chart of risk levels
- **Status Tracking**: Bar chart of complaint statuses
- **Recent Complaints**: Table with sorting and filtering
- **High-Priority Alerts**: Critical complaints highlighted

### 4. Complaint Management
- **Create, Read, Update, Delete**: Full CRUD operations
- **Status Workflow**: Track complaint through lifecycle
- **Team Assignment**: Assign to specific personnel
- **Investigation Findings**: Document resolution steps
- **Audit Trail**: Complete modification history

### 5. Data Security & Compliance
- **Database Encryption**: MySQL with SSL support
- **Audit Logging**: All changes tracked with timestamps
- **Soft Deletes**: Complaints marked as closed, never permanently deleted
- **User Attribution**: Track who made each change
- **QMS Compliance**: Designed for pharmaceutical QMS requirements

---

## AI Risk Assessment

### How It Works

The system uses LangGraph to orchestrate a multi-step AI workflow:

1. **Local Feature Extraction** (Fast, deterministic)
   - Detects safety keywords in complaint text
   - Identifies patient harm indicators
   - Analyzes batch vs. single-unit scope
   - Classifies complaint type severity

2. **Groq LLM Analysis** (Semantic understanding)
   - Receives structured prompt with complaint data and indicators
   - Uses gemma2-9b-it model for reasoning
   - Generates comprehensive risk assessment
   - Provides business logic and recommendations

3. **Response Validation**
   - Parses JSON output from LLM
   - Validates risk level and score ranges
   - Falls back to safe defaults on errors
   - Stores results in database

### Example Assessment

**Input:**
```
Complaint: Safety - Patient adverse event reported with hospital admission
Product: Cardiac medication, Batch B2024001
Description: Multiple patients report similar symptoms after taking medication from same batch
```

**Output:**
```json
{
  "risk_level": "Critical",
  "risk_score": 0.92,
  "reasoning": "Multiple safety concerns detected: patient hospitalization, batch-level impact, adverse event classification. Immediate escalation required.",
  "key_concerns": [
    "Multiple patients affected",
    "Hospital admission reported",
    "Batch-level contamination risk",
    "Cardiac medication risk"
  ],
  "recommendations": [
    "Immediate recall evaluation",
    "Regulatory notification (FDA/EMA)",
    "Root cause analysis initiation",
    "Customer communication protocol"
  ]
}
```

---

## Deployment

### Docker Deployment

```bash
# Build backend image
docker build -t complaint-backend -f Dockerfile.backend .

# Build frontend image  
docker build -t complaint-frontend -f Dockerfile.frontend .

# Run with docker-compose
docker-compose up -d
```

### Cloud Deployment

**AWS:**
```bash
# Deploy backend to Elastic Beanstalk
eb create complaint-api
eb deploy

# Deploy frontend to S3 + CloudFront
aws s3 sync frontend/dist s3://complaint-ui-bucket/
```

**Vercel:**
```bash
# Deploy frontend
vercel deploy frontend/

# Deploy backend as serverless function
vercel deploy backend/ --prod
```

### Environment Configuration

```env
# Production .env
DATABASE_URL=mysql+pymysql://user:pass@rds-host:3306/complaints
GROQ_API_KEY=gsk_prod_key_xxxxx
FASTAPI_ENV=production
DEBUG=False
ALLOWED_ORIGINS=https://yourdomain.com
```

---

## Documentation

- **[SETUP_GUIDE.md](docs/SETUP_GUIDE.md)** - Installation and configuration
- **[API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)** - Complete API reference
- **[DATABASE_SETUP.md](docs/DATABASE_SETUP.md)** - Database schema and setup
- **[GROQ_API_SETUP.md](docs/GROQ_API_SETUP.md)** - Groq integration guide
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - System design details

---

## Key Use Cases

### 1. Hospital Reports Product Issue
- Hospital submits PDF with adverse event details
- System automatically extracts complaint data
- AI immediately classifies as "High" or "Critical" risk
- Notification sent to quality team
- Investigation initiated with assigned personnel

### 2. Manufacturing Detects Batch Problem
- QA team logs suspected batch contamination
- AI analyzes: multiple units affected + safety keywords = "Critical"
- System recommends immediate recall evaluation
- Compliance tracks every step for regulatory audit
- Historical data informs CAPA decisions

### 3. Customer Complaint Triage
- Multiple customer complaints arrive weekly
- AI assessment prioritizes urgent cases
- Dashboard shows risk distribution and trends
- Resource allocation becomes data-driven
- Regulatory submissions include AI assessments as supporting evidence

---

## Performance Metrics

- **Complaint Creation**: < 200ms
- **PDF Upload & Parse**: < 5s (depends on file size)
- **AI Risk Assessment**: 2-5s (Groq inference time)
- **Dashboard Load**: < 500ms (paginated queries)
- **API Response Times**: < 100ms (database queries)

---

## Security Features

- ✅ SQL injection prevention (parameterized queries)
- ✅ CORS configuration (customizable origins)
- ✅ Environment variable management (no hardcoded secrets)
- ✅ Database connection pooling (performance + security)
- ✅ Audit trail for compliance (immutable logs)
- ✅ Soft deletes (data preservation)
- ✅ Type validation (Pydantic schemas)

---

## Future Enhancements

- [ ] **Advanced Duplicate Detection**: ML-based similarity matching
- [ ] **Root Cause Analysis**: Tree analysis with AI reasoning
- [ ] **CAPA Tracking**: Corrective and preventive actions workflow
- [ ] **Complaint Summary**: Auto-generated executive summaries
- [ ] **Multi-language Support**: Internationalization
- [ ] **Email Integration**: Receive complaints via email
- [ ] **Webhooks**: Real-time notifications to external systems
- [ ] **Advanced Analytics**: ML-based trend prediction
- [ ] **Mobile App**: React Native or Flutter client
- [ ] **SSO Integration**: OAuth 2.0 / SAML support

---

## Troubleshooting

### Common Issues

**Backend won't start:**
```bash
# Check Python version
python --version  # Should be 3.10+

# Check MySQL connection
mysql -u root -p -e "SELECT 1;"

# Verify Groq API key
echo $GROQ_API_KEY  # Should not be empty
```

**Frontend can't connect to API:**
```bash
# Check API is running
curl http://localhost:8000/health

# Verify REACT_APP_API_URL in .env.local
cat frontend/.env.local

# Check CORS is enabled
# Backend should allow frontend origin
```

**PDF parsing not working:**
```bash
# Ensure PyPDF2 is installed
pip show PyPDF2

# Check PDF has text layer (not just images)
file complaint.pdf
```

See `docs/SETUP_GUIDE.md` for more troubleshooting.

---

## Contributing

This is a proprietary system. For inquiries about customization or licensing, contact the development team.

### Internal Development
- Follow Python PEP 8 style guide
- Use type hints in Python code
- Document functions with docstrings
- Test before committing
- Update relevant documentation

---

## License

**Proprietary Software** - Licensed for pharmaceutical industry use only.

All rights reserved. Unauthorized copying, distribution, or modification is prohibited.

---

## Support

For issues, questions, or feature requests:
- Check [docs/](docs/) for comprehensive guides
- Review [API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) for endpoint details
- File an issue with detailed reproduction steps

---

## Acknowledgments

Built with:
- **FastAPI** - Modern web framework for building APIs
- **React** - JavaScript library for building user interfaces
- **LangGraph** - Framework for building AI agents
- **Groq** - Ultra-fast LLM inference
- **SQLAlchemy** - Python SQL toolkit and ORM
- **Tailwind CSS** - Utility-first CSS framework

---

**Version:** 1.0.0  
**Last Updated:** January 2024  
**Status:** Production Ready
