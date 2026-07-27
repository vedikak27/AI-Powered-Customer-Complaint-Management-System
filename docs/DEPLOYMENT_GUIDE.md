# Production Deployment Guide

Complete guide for deploying CompliAI to production environments.

---

## Pre-Deployment Checklist

### Code Quality
- [ ] Run all tests: `python backend/test_ai_agent.py`
- [ ] API tests pass: `python backend/test_api.py`
- [ ] No console errors in browser DevTools
- [ ] Code reviewed for security issues
- [ ] All dependencies up to date

### Configuration
- [ ] Environment variables configured for production
- [ ] Database credentials are strong
- [ ] Groq API key is valid and has sufficient quota
- [ ] CORS origins properly configured
- [ ] SSL/TLS certificates prepared

### Data & Security
- [ ] Database backup strategy defined
- [ ] Sensitive data not hardcoded
- [ ] SQL injection prevention verified
- [ ] Authentication/authorization rules defined
- [ ] Rate limiting configured

### Performance
- [ ] Database indexes created
- [ ] Query performance tested
- [ ] Frontend bundle size optimized
- [ ] Load testing completed
- [ ] CDN strategy planned

---

## Option 1: Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose installed
- Docker Hub account (for image registry)

### Setup

1. **Build Docker images:**
   ```bash
   docker-compose build
   ```

2. **Start services:**
   ```bash
   docker-compose up -d
   ```

3. **Verify services running:**
   ```bash
   docker-compose ps
   ```

4. **View logs:**
   ```bash
   docker-compose logs -f backend
   docker-compose logs -f frontend
   ```

### Docker Compose Configuration

The `docker-compose.yml` includes:
- **Backend** (FastAPI on port 8000)
- **Frontend** (Vite dev server on port 5173)
- **MySQL** (port 3306)

### Scaling

Scale backend services:
```bash
docker-compose up -d --scale backend=3
```

Use load balancer (e.g., Nginx) to distribute traffic.

---

## Option 2: AWS Deployment

### Architecture
```
API Gateway → ECS (FastAPI)
           ↓
         RDS (MySQL)
         ↓
Route 53 → CloudFront → S3 (React Frontend)
```

### Backend Deployment (ECS)

1. **Create ECR repository:**
   ```bash
   aws ecr create-repository --repository-name compliai-backend
   ```

2. **Build and push image:**
   ```bash
   docker build -t compliai-backend backend/
   docker tag compliai-backend:latest <account>.dkr.ecr.<region>.amazonaws.com/compliai-backend:latest
   docker push <account>.dkr.ecr.<region>.amazonaws.com/compliai-backend:latest
   ```

3. **Create ECS task definition:**
   - Image: ECR repository URL
   - Memory: 1GB
   - CPU: 512
   - Port: 8000
   - Environment variables: Point to RDS instance

4. **Create ECS service:**
   - Desired count: 2-3
   - Load balancer: Application Load Balancer
   - Health check: `/health` endpoint

### Database Deployment (RDS)

1. **Create RDS MySQL instance:**
   ```bash
   aws rds create-db-instance \
     --db-instance-identifier complaint-system-db \
     --db-instance-class db.t3.micro \
     --engine mysql \
     --master-username admin \
     --master-user-password <strong-password> \
     --allocated-storage 100
   ```

2. **Configure security group:**
   - Allow port 3306 from ECS security group only
   - Restrict direct internet access

3. **Initialize database:**
   - Connect from ECS task
   - Run migrations
   - Load initial schema

4. **Enable automated backups:**
   - Backup retention: 30 days
   - Multi-AZ deployment for high availability

### Frontend Deployment (CloudFront + S3)

1. **Build React app:**
   ```bash
   cd frontend
   npm run build
   ```

2. **Create S3 bucket:**
   ```bash
   aws s3 mb s3://compliai-frontend-prod
   ```

3. **Upload files:**
   ```bash
   aws s3 sync build/ s3://compliai-frontend-prod/ --delete
   ```

4. **Configure CloudFront distribution:**
   - Origin: S3 bucket
   - Default root object: `index.html`
   - Cache behavior: Cache all
   - TTL: 86400 seconds (24 hours)

5. **Update API endpoints in frontend:**
   - Point to API Gateway URL
   - Update CORS headers

### API Gateway Setup

1. **Create API Gateway:**
   - Type: REST API
   - Name: compliai-api

2. **Create resources and methods:**
   - `/complaints` → ECS target
   - `/health` → ECS target

3. **Configure stages:**
   - Production
   - Staging

4. **Enable CORS:**
   - Allow Origins: CloudFront domain
   - Allow Methods: GET, POST, PUT, DELETE, OPTIONS

---

## Option 3: Google Cloud Deployment

### Architecture
```
Cloud Run (FastAPI) → Cloud SQL (MySQL)
        ↓
    Cloud Storage → Cloud CDN (React Frontend)
```

### Backend (Cloud Run)

1. **Build and push to Artifact Registry:**
   ```bash
   gcloud builds submit --tag gcr.io/<project>/compliai-backend
   ```

2. **Deploy to Cloud Run:**
   ```bash
   gcloud run deploy compliai-backend \
     --image gcr.io/<project>/compliai-backend \
     --platform managed \
     --region us-central1 \
     --memory 2Gi \
     --cpu 2 \
     --allow-unauthenticated
   ```

3. **Configure environment variables:**
   - DATABASE_URL: Cloud SQL connection string
   - GROQ_API_KEY: Groq API key

### Database (Cloud SQL)

1. **Create MySQL instance:**
   ```bash
   gcloud sql instances create complaint-system \
     --database-version MYSQL_8_0 \
     --tier db-f1-micro \
     --region us-central1
   ```

2. **Create database:**
   ```bash
   gcloud sql databases create complaint_system
   ```

3. **Initialize schema:**
   - Use Cloud Shell to connect
   - Run database initialization scripts

### Frontend (Cloud Storage + CDN)

1. **Build React app:**
   ```bash
   npm run build
   ```

2. **Create Cloud Storage bucket:**
   ```bash
   gsutil mb gs://compliai-frontend/
   ```

3. **Upload files:**
   ```bash
   gsutil -m cp -r build/* gs://compliai-frontend/
   ```

4. **Enable Cloud CDN:**
   - Create backend bucket
   - Configure cache policy
   - Set origin: Cloud Storage bucket

---

## Option 4: Azure Deployment

### Architecture
```
App Service (FastAPI) → Azure SQL (MySQL)
           ↓
    Static Web Apps (React Frontend)
```

### Backend (App Service)

1. **Create App Service Plan:**
   ```bash
   az appservice plan create \
     --name compliai-plan \
     --resource-group complaint-rg \
     --sku B2
   ```

2. **Create Web App:**
   ```bash
   az webapp create \
     --resource-group complaint-rg \
     --plan compliai-plan \
     --name compliai-backend
   ```

3. **Deploy from GitHub:**
   - Connect GitHub repo
   - Configure deployment from `backend` folder
   - Set startup command: `gunicorn app.main:app`

### Database (Azure SQL)

1. **Create server:**
   ```bash
   az sql server create \
     --resource-group complaint-rg \
     --name compliai-server \
     --admin-user sqladmin
   ```

2. **Create database:**
   ```bash
   az sql db create \
     --resource-group complaint-rg \
     --server compliai-server \
     --name complaint_system \
     --service-objective S0
   ```

### Frontend (Static Web Apps)

1. **Deploy to Static Web Apps:**
   ```bash
   az staticwebapp create \
     --name compliai-frontend \
     --resource-group complaint-rg \
     --source frontend \
     --branch main
   ```

2. **Configure routing:**
   - Fallback route for SPA: `index.html`

---

## Option 5: Vercel Deployment (Frontend Only)

### Prerequisites
- Vercel account
- GitHub repository connected

### Steps

1. **Import project to Vercel:**
   - Go to vercel.com/new
   - Import GitHub repository
   - Select `frontend` directory

2. **Configure build:**
   - Framework: React
   - Build command: `npm run build`
   - Output directory: `dist`

3. **Set environment variables:**
   - `VITE_API_URL`: Production API URL
   - Configure for both Preview and Production

4. **Deploy:**
   - Auto-deploy on push to main
   - Staging builds for pull requests

---

## Environment Variables for Production

### Backend (.env)

```env
# Database
DATABASE_URL=mysql+pymysql://user:password@host:3306/complaint_system

# AI/Groq
GROQ_API_KEY=your_groq_key_here

# FastAPI
FASTAPI_ENV=production
DEBUG=False
LOG_LEVEL=INFO

# Server
SERVER_HOST=0.0.0.0
SERVER_PORT=8000

# CORS
ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Security
SECRET_KEY=generate_strong_random_key

# Optional
SENTRY_DSN=your_sentry_dsn_for_error_monitoring
```

### Frontend (.env)

```env
VITE_API_URL=https://api.yourdomain.com
VITE_ENV=production
```

---

## SSL/TLS Certificates

### AWS (ACM)
```bash
aws acm request-certificate \
  --domain-name yourdomain.com \
  --subject-alternative-names www.yourdomain.com \
  --validation-method DNS
```

### Google Cloud
```bash
gcloud compute ssl-certificates create compliai-ssl \
  --certificate-path cert.pem \
  --private-key-path key.pem
```

### Azure
```bash
az appservice certificate create \
  --resource-group complaint-rg \
  --name compliai-cert \
  --certificate-path cert.pfx
```

---

## Monitoring & Logging

### Application Monitoring

Set up monitoring for:
- Request latency (p50, p95, p99)
- Error rate and types
- Database query performance
- AI assessment time
- Memory and CPU usage

### Tools
- **Datadog**: Comprehensive APM
- **New Relic**: Full-stack monitoring
- **Prometheus + Grafana**: Open-source
- **CloudWatch**: AWS native
- **Stackdriver**: Google Cloud native
- **Application Insights**: Azure native

### Key Metrics to Monitor

```
Backend:
  - HTTP request count and latency
  - AI assessment processing time
  - Database connection pool usage
  - Error rates and types
  - Groq API call success rate

Database:
  - Connection pool usage
  - Query execution time (p95, p99)
  - Disk space usage
  - Replication lag (if applicable)

Frontend:
  - Page load time
  - First Contentful Paint (FCP)
  - Largest Contentful Paint (LCP)
  - Cumulative Layout Shift (CLS)
  - JavaScript error rate
```

### Alerting

Configure alerts for:
- Error rate > 1%
- API latency p95 > 2s
- Database connection pool > 80%
- Disk usage > 80%
- Groq API failures > 5 in 5 min

---

## Database Backups & Recovery

### Automated Backups

```bash
# AWS RDS
aws rds modify-db-instance \
  --db-instance-identifier complaint-system-db \
  --backup-retention-period 30

# Azure SQL
az sql db create \
  --retention-days 30
```

### Manual Backup

```bash
# MySQL backup
mysqldump -u root -p complaint_system > backup_$(date +%Y%m%d_%H%M%S).sql

# AWS RDS
aws rds create-db-snapshot \
  --db-instance-identifier complaint-system-db \
  --db-snapshot-identifier backup-$(date +%Y%m%d)
```

### Point-in-Time Recovery

Restore from backup:
```bash
mysql -u root -p complaint_system < backup_YYYYMMDD_HHMMSS.sql
```

---

## Performance Optimization

### Frontend

1. **Code splitting:**
   ```javascript
   const Dashboard = lazy(() => import('./pages/Dashboard'));
   ```

2. **Image optimization:**
   - Use WebP format
   - Compress with TinyPNG/ImageOptim

3. **Bundle analysis:**
   ```bash
   npm run build -- --analyze
   ```

### Backend

1. **Database query optimization:**
   - Add indexes on frequently filtered fields
   - Use EXPLAIN to analyze slow queries

2. **Caching:**
   - Redis for complaint query results
   - LRU cache for AI assessments

3. **Connection pooling:**
   ```python
   pool_size=20
   max_overflow=40
   ```

### Infrastructure

1. **CDN for static assets:**
   - CloudFront (AWS)
   - Cloud CDN (GCP)
   - Azure CDN

2. **Load balancing:**
   - Distribute across multiple instances
   - Health checks and auto-scaling

3. **Database replication:**
   - Read replicas for reporting queries
   - Primary for writes

---

## Security Best Practices

### API Security
- [ ] Enable HTTPS/TLS only
- [ ] Implement rate limiting
- [ ] Add API authentication (OAuth2, JWT)
- [ ] Validate and sanitize all inputs
- [ ] Use parameterized queries

### Database Security
- [ ] Encrypt connections (SSL)
- [ ] Use strong passwords
- [ ] Enable encryption at rest
- [ ] Restrict IP access
- [ ] Enable audit logging

### Application Security
- [ ] Regular dependency updates
- [ ] Security scanning (OWASP, Snyk)
- [ ] Secrets management (AWS Secrets Manager, etc.)
- [ ] Error handling without information leakage
- [ ] CORS properly configured

### Infrastructure Security
- [ ] Use private subnets for databases
- [ ] Security groups/firewall rules
- [ ] DDoS protection
- [ ] Web Application Firewall (WAF)
- [ ] Regular security audits

---

## Disaster Recovery Plan

### RTO/RPO Targets
- **RTO** (Recovery Time Objective): 1 hour
- **RPO** (Recovery Point Objective): 15 minutes

### Failover Procedure

1. **Database failover:**
   - Automated multi-AZ failover
   - Or manual RDS promotion of read replica

2. **Application failover:**
   - Auto Scaling Group in another region
   - DNS failover to backup region

3. **Frontend failover:**
   - Route 53 health checks
   - Failover to backup CloudFront

### Testing Recovery
- Monthly disaster recovery drill
- Document recovery procedures
- Keep runbooks updated

---

## Cost Optimization

### AWS
- Use Reserved Instances for stable workload
- Use Spot instances for batch jobs
- S3 lifecycle policies for old data
- CloudFront edge caching

### GCP
- Committed Use Discounts
- Preemptible VMs
- Cloud Storage nearline for archives

### Azure
- Reserved Instances
- Spot VMs
- Storage tiering

---

## Rollback Procedure

If deployment fails:

1. **Database:**
   - Restore from pre-deployment backup
   - Verify data integrity

2. **Backend:**
   - Revert to previous container image
   - Update ECS task definition

3. **Frontend:**
   - Rollback CloudFront cache invalidation
   - Redeploy previous build to S3

4. **Verification:**
   - Run smoke tests
   - Monitor error rates
   - Verify all systems responding

---

## Post-Deployment Checklist

- [ ] All services responding on health check
- [ ] Database initialized with schema
- [ ] Groq API connectivity verified
- [ ] Frontend accessible and loading
- [ ] Create test complaint from form
- [ ] Create test complaint from PDF
- [ ] AI assessment processing
- [ ] Dashboard displaying data
- [ ] Audit logs being recorded
- [ ] Backups scheduled
- [ ] Monitoring alerts configured
- [ ] SSL/TLS working
- [ ] CORS properly configured
- [ ] Rate limiting active
- [ ] Logging to centralized service

---

## Maintenance Schedule

### Daily
- Monitor error rates and latency
- Check disk space usage
- Verify backup completion

### Weekly
- Review slow query logs
- Check for security updates
- Test recovery procedures

### Monthly
- Database optimization (ANALYZE, OPTIMIZE)
- Update dependencies
- Security audit
- Capacity planning

### Quarterly
- Major version updates
- Disaster recovery drill
- Performance review
- Cost analysis

---

## Support & Escalation

### Tier 1 Support
- Automated monitoring alerts
- Health check endpoints
- Error logging

### Tier 2 Support
- Database administrator
- Backend engineer
- Frontend engineer

### Tier 3 Support
- Infrastructure engineer
- Security engineer
- Architect

---

For questions about specific cloud providers, see cloud-specific documentation:
- AWS: https://docs.aws.amazon.com/
- GCP: https://cloud.google.com/docs/
- Azure: https://learn.microsoft.com/en-us/azure/
