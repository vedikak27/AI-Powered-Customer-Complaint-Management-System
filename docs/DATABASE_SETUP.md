# Database Setup Guide

## Overview
The Complaint Management System uses MySQL as the primary database. This guide provides step-by-step instructions for setting up the database locally and in production.

## Prerequisites
- MySQL 8.0 or higher installed
- MySQL command-line client or MySQL Workbench
- Python with SQLAlchemy installed (handled by requirements.txt)

## Local Database Setup

### 1. Create Database
```bash
# Connect to MySQL
mysql -u root -p

# Create database
CREATE DATABASE complaint_system;

# Create user with appropriate permissions
CREATE USER 'complaint_user'@'localhost' IDENTIFIED BY 'secure_password_here';
GRANT ALL PRIVILEGES ON complaint_system.* TO 'complaint_user'@'localhost';
FLUSH PRIVILEGES;

# Verify
SHOW DATABASES;
```

### 2. Configure Connection String
Update `.env` file with your database connection:

```
DATABASE_URL=mysql+pymysql://complaint_user:secure_password_here@localhost:3306/complaint_system
```

### 3. Initialize Database Schema
The SQLAlchemy models will automatically create all tables on first run:

```bash
cd backend
python -c "from config.database import init_db; init_db()"
```

Or run the FastAPI server which triggers initialization on startup:

```bash
uvicorn app.main:app --reload
```

## Database Schema

### Tables Created

#### 1. **complaints** (Main Table)
Stores core complaint information and AI assessment results.

```
- id (INT, PK)
- complaint_id (VARCHAR 50, UNIQUE)
- complaint_type (VARCHAR 100)
- date_received (DATETIME)
- date_reported (DATETIME)
- product_name (VARCHAR 255)
- batch_lot_number (VARCHAR 100)
- product_code (VARCHAR 50)
- customer_name (VARCHAR 255)
- customer_email (VARCHAR 255)
- customer_phone (VARCHAR 20)
- customer_location (VARCHAR 255)
- description (TEXT)
- detailed_description (TEXT)
- issue_location (VARCHAR 255)
- findings (TEXT)
- risk_level (ENUM: Critical, High, Medium, Low)
- risk_score (FLOAT)
- risk_reasoning (TEXT)
- completeness_score (FLOAT)
- missing_fields (JSON)
- is_potential_duplicate (BOOLEAN)
- duplicate_complaint_ids (JSON)
- status (ENUM: Draft, Submitted, Under Review, In Progress, Resolved, Closed)
- assigned_to (VARCHAR 255)
- capa_recommended (BOOLEAN)
- capa_recommendations (JSON)
- capa_id (VARCHAR 50)
- complaint_summary (TEXT)
- created_by (VARCHAR 255)
- created_at (DATETIME)
- updated_at (DATETIME)
- source (VARCHAR 50: form, pdf, email)
```

#### 2. **complaint_audit_logs** (Audit Trail)
Tracks all modifications to complaints for regulatory compliance.

```
- id (INT, PK)
- complaint_id (VARCHAR 50, FK)
- action (VARCHAR 100)
- changed_by (VARCHAR 255)
- old_value (TEXT)
- new_value (TEXT)
- timestamp (DATETIME)
```

#### 3. **ai_assessment_cache** (Performance Optimization)
Caches AI assessment results to avoid redundant processing.

```
- id (INT, PK)
- complaint_id (VARCHAR 50, UNIQUE, FK)
- risk_assessment (JSON)
- completeness_check (JSON)
- duplicate_check (JSON)
- created_at (DATETIME)
- updated_at (DATETIME)
```

## Backup and Restore

### Backup
```bash
mysqldump -u complaint_user -p complaint_system > backup_$(date +%Y%m%d_%H%M%S).sql
```

### Restore
```bash
mysql -u complaint_user -p complaint_system < backup_file.sql
```

## Indexes
The SQLAlchemy models automatically create indexes on:
- `complaint_id` (primary and unique)
- `complaint_type`
- `status`
- `risk_level`
- `date_received`
- `created_at`

## Connection Pooling
The FastAPI application uses connection pooling with:
- Pool size: 10
- Max overflow: 20
- Pool pre-ping enabled (validates connections before use)

## Migration Strategy
For future schema changes:

1. Modify the SQLAlchemy models in `backend/models/complaint.py`
2. Use Alembic for version control (setup script provided)
3. Generate migration: `alembic revision --autogenerate -m "description"`
4. Apply migration: `alembic upgrade head`

## Troubleshooting

### Connection Issues
```
Error: Can't connect to MySQL server
Solution: 
1. Verify MySQL is running: sudo systemctl status mysql
2. Check connection string in .env
3. Verify user permissions: SHOW GRANTS FOR 'complaint_user'@'localhost';
```

### Table Creation Issues
```
Error: Table already exists
Solution: Drop database and recreate: DROP DATABASE complaint_system;
```

### Performance Optimization
- Regularly analyze tables: `ANALYZE TABLE complaints;`
- Monitor query performance in slow query log
- Add indexes for frequently queried fields
- Archive old complaints (older than 1 year) to separate table

## Production Deployment

1. Use managed MySQL service (AWS RDS, Google Cloud SQL, Azure Database for MySQL)
2. Enable SSL/TLS for connections
3. Set strong passwords
4. Configure automated backups
5. Set up read replicas for high availability
6. Monitor connection pool usage
7. Configure query logging and monitoring
