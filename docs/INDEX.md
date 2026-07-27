# CompliAI Documentation Index

## Welcome to CompliAI

An AI-powered pharmaceutical complaint management system built with React, Python FastAPI, LangGraph, and Groq.

---

## 📚 Quick Navigation

### Getting Started (New Users)

1. **First Time Setup** → [`GETTING_STARTED.md`](../GETTING_STARTED.md)
   - 15-minute quick start
   - One-command setup
   - Minimal configuration

2. **Detailed Setup** → [`docs/SETUP_GUIDE.md`](SETUP_GUIDE.md)
   - Step-by-step installation
   - Environment configuration
   - Troubleshooting

### Understanding the System

3. **Architecture Overview** → [`docs/ARCHITECTURE.md`](ARCHITECTURE.md)
   - System design
   - Component interaction
   - Data flow diagrams

4. **Implementation Details** → [`IMPLEMENTATION_SUMMARY.md`](../IMPLEMENTATION_SUMMARY.md)
   - Code organization
   - Module descriptions
   - Key functions

### Working with the System

5. **API Reference** → [`docs/API_DOCUMENTATION.md`](API_DOCUMENTATION.md)
   - Complete endpoint documentation
   - Request/response examples
   - Error codes

6. **Demo & Features** → [`docs/DEMO_GUIDE.md`](DEMO_GUIDE.md)
   - Feature walkthrough
   - Demo scenarios
   - UI navigation

### Testing & Quality

7. **Testing Guide** → [`docs/TESTING_GUIDE.md`](TESTING_GUIDE.md)
   - 10 test scenarios
   - Manual testing steps
   - Performance checks

### Deployment

8. **Deployment Guide** → [`docs/DEPLOYMENT.md`](DEPLOYMENT.md)
   - Docker deployment
   - Cloud options
   - Production checklist

---

## 📖 Complete Documentation Map

### Setup & Configuration (970 lines)

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [`GETTING_STARTED.md`](../GETTING_STARTED.md) | Quick 15-minute setup | 5 min |
| [`SETUP_GUIDE.md`](SETUP_GUIDE.md) | Detailed installation guide | 20 min |
| [`GROQ_API_SETUP.md`](GROQ_API_SETUP.md) | Configure Groq LLM integration | 15 min |
| [`DATABASE_SETUP.md`](DATABASE_SETUP.md) | MySQL database configuration | 10 min |

### Architecture & Design (742 lines)

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Complete system architecture | 30 min |
| [`BUILD_SUMMARY.md`](../BUILD_SUMMARY.md) | Build overview and statistics | 15 min |

### API & Development (475 lines)

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [`API_DOCUMENTATION.md`](API_DOCUMENTATION.md) | Complete API reference | 25 min |

### Features & Demo (579 lines)

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [`DEMO_GUIDE.md`](DEMO_GUIDE.md) | Feature walkthrough and demo | 20 min |

### Quality Assurance (351 lines)

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [`TESTING_GUIDE.md`](TESTING_GUIDE.md) | Comprehensive test scenarios | 25 min |

### Production (511 lines)

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [`DEPLOYMENT.md`](DEPLOYMENT.md) | Production deployment guide | 30 min |

### Project Overview (1,710 lines)

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [`../README.md`](../README.md) | Main project README | 15 min |
| [`../IMPLEMENTATION_SUMMARY.md`](../IMPLEMENTATION_SUMMARY.md) | Detailed implementation overview | 20 min |
| [`../PROJECT_COMPLETION.md`](../PROJECT_COMPLETION.md) | Project deliverables | 10 min |

---

## 🎯 Common Tasks

### I want to...

#### Set Up the System

**Just started?**
→ Start with [`GETTING_STARTED.md`](../GETTING_STARTED.md) (5 min setup)

**Need detailed instructions?**
→ Read [`SETUP_GUIDE.md`](SETUP_GUIDE.md)

**Configure Groq AI?**
→ Follow [`GROQ_API_SETUP.md`](GROQ_API_SETUP.md)

**Set up database?**
→ See [`DATABASE_SETUP.md`](DATABASE_SETUP.md)

#### Understand How It Works

**See system architecture?**
→ Read [`ARCHITECTURE.md`](ARCHITECTURE.md)

**Understand the codebase?**
→ Check [`../IMPLEMENTATION_SUMMARY.md`](../IMPLEMENTATION_SUMMARY.md)

**See a feature demo?**
→ Watch [`DEMO_GUIDE.md`](DEMO_GUIDE.md)

#### Build & Integrate

**Use the APIs?**
→ Read [`API_DOCUMENTATION.md`](API_DOCUMENTATION.md)

**Write custom code?**
→ See [`ARCHITECTURE.md`](ARCHITECTURE.md) → "Development Guidelines"

#### Test the System

**Run tests?**
→ Follow [`TESTING_GUIDE.md`](TESTING_GUIDE.md)

**Debug issues?**
→ See troubleshooting in relevant doc

#### Deploy to Production

**Deploy the system?**
→ Read [`DEPLOYMENT.md`](DEPLOYMENT.md)

**Set up monitoring?**
→ See "Monitoring & Maintenance" in [`DEPLOYMENT.md`](DEPLOYMENT.md)

---

## 📊 Documentation Statistics

- **Total Lines:** 4,700+
- **Total Documents:** 12
- **Setup & Config:** 970 lines
- **Architecture:** 742 lines
- **API Reference:** 475 lines
- **Features & Demo:** 579 lines
- **Testing:** 351 lines
- **Deployment:** 511 lines
- **Project Overview:** 1,710 lines

---

## 🏗️ Project Structure

```
compliai/
├── README.md                           Main project documentation
├── GETTING_STARTED.md                  Quick start guide (15 min)
├── BUILD_SUMMARY.md                    Build overview
├── IMPLEMENTATION_SUMMARY.md           Code organization
├── PROJECT_COMPLETION.md               Deliverables
│
├── backend/
│   ├── app/                           FastAPI application
│   ├── models/                        Database models
│   ├── schemas/                       Request/response schemas
│   ├── agents/                        LangGraph AI agents
│   ├── services/                      Business logic
│   ├── config/                        Configuration
│   ├── utils/                         Utilities
│   └── requirements.txt               Dependencies
│
├── frontend/
│   ├── src/
│   │   ├── pages/                     React pages
│   │   ├── components/                Reusable components
│   │   ├── redux/                     State management
│   │   ├── utils/                     Frontend utilities
│   │   └── styles/                    Styling
│   ├── package.json                   Dependencies
│   └── vite.config.js                 Build configuration
│
├── docs/
│   ├── INDEX.md                       This file
│   ├── SETUP_GUIDE.md                 Installation instructions
│   ├── GROQ_API_SETUP.md              Groq configuration
│   ├── DATABASE_SETUP.md              MySQL setup
│   ├── ARCHITECTURE.md                System design
│   ├── API_DOCUMENTATION.md           API reference
│   ├── DEMO_GUIDE.md                  Feature walkthrough
│   ├── TESTING_GUIDE.md               Test scenarios
│   └── DEPLOYMENT.md                  Production deployment
│
├── Dockerfile.backend                 Backend container
├── Dockerfile.frontend                Frontend container
├── docker-compose.yml                 Full stack
├── quickstart.sh                       Auto setup (Linux/Mac)
├── quickstart.bat                      Auto setup (Windows)
└── .gitignore                          Git configuration
```

---

## 🚀 Quick Start Paths

### Path 1: 5-Minute Setup (Try It Out)

1. Read: [`GETTING_STARTED.md`](../GETTING_STARTED.md) (5 min)
2. Run: `./quickstart.sh` (1 min)
3. Visit: http://localhost:3000

**Total: 6 minutes**

### Path 2: Complete Setup (Detailed)

1. Read: [`SETUP_GUIDE.md`](SETUP_GUIDE.md) (20 min)
2. Configure Groq: [`GROQ_API_SETUP.md`](GROQ_API_SETUP.md) (15 min)
3. Setup Database: [`DATABASE_SETUP.md`](DATABASE_SETUP.md) (10 min)
4. Start services: Run commands in setup guide (5 min)

**Total: 50 minutes**

### Path 3: Understanding the System

1. Read: [`ARCHITECTURE.md`](ARCHITECTURE.md) (30 min)
2. Read: [`API_DOCUMENTATION.md`](API_DOCUMENTATION.md) (25 min)
3. Read: [`IMPLEMENTATION_SUMMARY.md`](../IMPLEMENTATION_SUMMARY.md) (20 min)
4. Try: [`DEMO_GUIDE.md`](DEMO_GUIDE.md) (20 min)

**Total: 95 minutes**

### Path 4: Production Deployment

1. Read: [`SETUP_GUIDE.md`](SETUP_GUIDE.md) (20 min)
2. Read: [`DEPLOYMENT.md`](DEPLOYMENT.md) (30 min)
3. Test: [`TESTING_GUIDE.md`](TESTING_GUIDE.md) (25 min)
4. Deploy to production (variable time)

**Total: 75+ minutes**

---

## 💡 Key Concepts

### What is CompliAI?

An AI-powered system for managing pharmaceutical customer complaints with:
- **Rich complaint input** (Form + PDF)
- **AI risk assessment** (Groq LLM)
- **Professional dashboard** (React)
- **Scalable backend** (FastAPI)
- **Solid database** (MySQL)

### Technology Stack

**Frontend:** React 18 + Redux + Vite  
**Backend:** Python FastAPI + SQLAlchemy  
**AI:** LangGraph + Groq API  
**Database:** MySQL 8.0+  
**Deployment:** Docker + Docker Compose  

### Main Features

✅ **Complaint Management** - Create, edit, track complaints  
✅ **PDF Processing** - Auto-extract data from PDFs  
✅ **AI Assessment** - Risk classification with Groq  
✅ **Dashboard** - Analytics and statistics  
✅ **Responsive UI** - Works on all devices  

### Bonus Features Ready

🔄 **Duplicate Detection**  
📊 **Completeness Checker**  
🎯 **CAPA Recommendations**  
📝 **Complaint Summary**  

---

## 🔧 Common Commands

### Setup (One-Time)

```bash
# Linux/Mac
chmod +x quickstart.sh && ./quickstart.sh

# Windows
quickstart.bat

# Docker (all platforms)
docker-compose up -d
```

### Development

```bash
# Backend
cd backend && source venv/bin/activate && uvicorn app.main:app --reload

# Frontend
cd frontend && npm run dev

# Both (in Docker)
docker-compose up -d
```

### Monitoring

```bash
# Check services
docker-compose ps

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Test API
curl http://localhost:8000/health
```

### Database

```bash
# Connect to database
docker-compose exec mysql mysql -u root -p

# View logs
docker-compose logs mysql

# Backup
docker-compose exec mysql mysqldump -u root -p complaint_system > backup.sql
```

---

## ⚠️ Troubleshooting Quick Links

| Issue | Solution |
|-------|----------|
| "Connection refused" | See [`SETUP_GUIDE.md`](SETUP_GUIDE.md) → Troubleshooting |
| "PDF parsing fails" | See [`TESTING_GUIDE.md`](TESTING_GUIDE.md) → Error Handling |
| "AI timeout" | See [`GROQ_API_SETUP.md`](GROQ_API_SETUP.md) → Troubleshooting |
| "Database error" | See [`DATABASE_SETUP.md`](DATABASE_SETUP.md) → Troubleshooting |
| "Deployment issues" | See [`DEPLOYMENT.md`](DEPLOYMENT.md) → Troubleshooting |

---

## 📞 Getting Help

### Documentation Hierarchy

1. **This file** → Overview and navigation
2. **Relevant guide** → Step-by-step instructions
3. **Troubleshooting section** → Common issues and fixes
4. **API/Architecture docs** → Technical details
5. **Source code** → Implementation details

### Steps to Get Unblocked

1. Read the relevant section in this INDEX
2. Find the appropriate guide
3. Follow step-by-step instructions
4. Check troubleshooting section
5. Review error messages carefully
6. Check application logs

---

## ✅ Success Checklist

### After Setup

- [ ] Backend runs on port 8000
- [ ] Frontend runs on port 3000
- [ ] Database is initialized
- [ ] Can access http://localhost:3000
- [ ] Groq API key is configured

### After First Test

- [ ] Can create a complaint
- [ ] Can upload and parse PDF
- [ ] AI assessment shows results
- [ ] Dashboard displays data
- [ ] No error messages in logs

### Before Production

- [ ] All services passing health checks
- [ ] Full test suite passes
- [ ] Performance meets expectations
- [ ] Backups are configured
- [ ] Monitoring is set up

---

## 📝 Documentation Notes

- **Accurate as of:** January 2024
- **Technology versions:** Python 3.10+, Node 18+, MySQL 8.0+
- **Total code:** 6,000+ lines
- **Total docs:** 4,700+ lines
- **Test scenarios:** 10+
- **API endpoints:** 10+

---

## 🎓 Learning Path

### For Beginners

1. Read: [`GETTING_STARTED.md`](../GETTING_STARTED.md)
2. Follow: Quickstart script
3. Try: Create a test complaint
4. Explore: Dashboard and features
5. Read: [`DEMO_GUIDE.md`](DEMO_GUIDE.md)

### For Developers

1. Read: [`ARCHITECTURE.md`](ARCHITECTURE.md)
2. Study: Source code organization
3. Read: [`API_DOCUMENTATION.md`](API_DOCUMENTATION.md)
4. Implement: Custom features
5. Deploy: [`DEPLOYMENT.md`](DEPLOYMENT.md)

### For DevOps

1. Read: [`DEPLOYMENT.md`](DEPLOYMENT.md)
2. Setup: Docker deployment
3. Configure: Environment variables
4. Monitor: System health
5. Backup: Data protection

---

## 🚀 Next Steps

**New to the project?**
→ Start with [`GETTING_STARTED.md`](../GETTING_STARTED.md)

**Ready to deploy?**
→ Go to [`DEPLOYMENT.md`](DEPLOYMENT.md)

**Want to understand everything?**
→ Read [`ARCHITECTURE.md`](ARCHITECTURE.md)

**Need specific help?**
→ Find your task in this INDEX

---

## 📜 License & Attribution

**Project:** CompliAI (AI-Powered Pharmaceutical Complaint Management)  
**Status:** ✅ Complete and Ready for Deployment  
**Documentation:** 4,700+ lines  
**Code:** 6,000+ lines  

---

**Happy using CompliAI! 🎉**

*For questions or issues, consult the appropriate guide in this documentation.*
