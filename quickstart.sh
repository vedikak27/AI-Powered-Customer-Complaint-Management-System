#!/bin/bash

# CompliAI - Quick Start Script
# Sets up the entire system with one command

set -e  # Exit on error

echo "=========================================="
echo "CompliAI - Quick Start Setup"
echo "=========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check prerequisites
echo -e "${YELLOW}Checking prerequisites...${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python 3 is not installed${NC}"
    exit 1
fi
echo "✓ Python 3 found: $(python3 --version)"

if ! command -v node &> /dev/null; then
    echo -e "${RED}Node.js is not installed${NC}"
    exit 1
fi
echo "✓ Node.js found: $(node --version)"

if ! command -v mysql &> /dev/null; then
    echo -e "${YELLOW}MySQL client not found (but MySQL service may still be running)${NC}"
fi

echo ""

# Backend Setup
echo -e "${YELLOW}Setting up Backend...${NC}"

cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate || . venv/Scripts/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt > /dev/null 2>&1

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo -e "${YELLOW}Please update backend/.env with your database URL and Groq API key${NC}"
fi

cd ..
echo -e "${GREEN}✓ Backend setup complete${NC}"
echo ""

# Frontend Setup
echo -e "${YELLOW}Setting up Frontend...${NC}"

cd frontend

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
fi

# Install dependencies
echo "Installing Node dependencies..."
npm install > /dev/null 2>&1

cd ..
echo -e "${GREEN}✓ Frontend setup complete${NC}"
echo ""

# Summary
echo "=========================================="
echo -e "${GREEN}Setup Complete!${NC}"
echo "=========================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Configure Backend Environment"
echo "   Edit: backend/.env"
echo "   Required:"
echo "   - DATABASE_URL (MySQL connection string)"
echo "   - GROQ_API_KEY (from https://console.groq.com/keys)"
echo ""
echo "2. Start Backend Server (in one terminal)"
echo "   cd backend"
echo "   source venv/bin/activate  # On Windows: venv\\Scripts\\activate"
echo "   uvicorn app.main:app --reload"
echo ""
echo "3. Start Frontend Server (in another terminal)"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "4. Open Application"
echo "   http://localhost:3000"
echo ""
echo "For detailed setup, see: docs/SETUP_GUIDE.md"
echo ""
