# Deployment Guide

## Overview

This guide covers deploying CompliAI to production environments. The system is containerized for easy deployment across cloud providers.

## Deployment Options

### Option 1: Docker Compose (Recommended for Single Server)

#### Prerequisites
- Docker installed
- Docker Compose installed
- MySQL running (or use docker-compose mysql service)
- Groq API key

#### Steps

1. **Prepare environment**
```bash
# Clone/copy project
git clone <repository> compliai
cd compliai

# Create .env file
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Edit backend/.env with production values
nano backend/.env
# Update:
# DATABASE_URL=mysql+pymysql://user:pass@mysql:3306/complaint_system
# GROQ_API_KEY=<your-groq-key>
# ENVIRONMENT=production
```

2. **Deploy stack**
```bash
# Start all services
docker-compose up -d

# Verify services
docker-compose ps

# Check logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

3. **Initialize database**
```bash
# Connect to database container
docker-compose exec mysql mysql -u root -p

# Run initialization (see DATABASE_SETUP.md)
```

4. **Verify deployment**
```bash
# Test backend health
curl http://localhost:8000/health

# Test frontend
open http://localhost:3000
```

### Option 2: Kubernetes Deployment

#### Prerequisites
- Kubernetes cluster (1.20+)
- kubectl configured
- Docker images pushed to registry

#### Setup

1. **Create namespace**
```bash
kubectl create namespace compliai
```

2. **Create secrets**
```bash
kubectl create secret generic compliai-secrets \
  --from-literal=groq-key=<your-key> \
  --from-literal=db-password=<db-pass> \
  -n compliai
```

3. **Deploy services**
```bash
# Create ConfigMaps, Services, Deployments
kubectl apply -f k8s/configmap.yaml -n compliai
kubectl apply -f k8s/mysql.yaml -n compliai
kubectl apply -f k8s/backend.yaml -n compliai
kubectl apply -f k8s/frontend.yaml -n compliai
```

4. **Verify deployment**
```bash
kubectl get pods -n compliai
kubectl logs -f deployment/backend -n compliai
```

### Option 3: Cloud Platforms

#### AWS (Elastic Container Service)

1. **Create ECR repositories**
```bash
aws ecr create-repository --repository-name compliai-backend
aws ecr create-repository --repository-name compliai-frontend
```

2. **Build and push images**
```bash
# Build backend
docker build -t compliai-backend -f Dockerfile.backend .
docker tag compliai-backend:latest <account>.dkr.ecr.<region>.amazonaws.com/compliai-backend:latest
docker push <account>.dkr.ecr.<region>.amazonaws.com/compliai-backend:latest

# Build frontend
docker build -t compliai-frontend -f Dockerfile.frontend .
docker tag compliai-frontend:latest <account>.dkr.ecr.<region>.amazonaws.com/compliai-frontend:latest
docker push <account>.dkr.ecr.<region>.amazonaws.com/compliai-frontend:latest
```

3. **Create ECS task definitions and services**
   - See AWS documentation for detailed steps

#### Heroku

```bash
# Install Heroku CLI
curl https://cli.heroku.com/install.sh | sh

# Login
heroku login

# Create apps
heroku create compliai-backend
heroku create compliai-frontend

# Set environment variables
heroku config:set GROQ_API_KEY=<key> -a compliai-backend
heroku config:set DATABASE_URL=<url> -a compliai-backend

# Deploy
git push heroku main
```

#### Vercel (Frontend Only)

1. Push code to GitHub
2. Connect repository to Vercel
3. Set environment variables
4. Deploy with one click

---

## Production Checklist

### Security

- [ ] Enable HTTPS/SSL
- [ ] Use strong database passwords
- [ ] Rotate API keys regularly
- [ ] Enable database backups
- [ ] Configure firewall rules
- [ ] Use environment variables for secrets
- [ ] Enable API rate limiting
- [ ] Implement CORS properly

### Performance

- [ ] Enable caching headers
- [ ] Compress responses (gzip)
- [ ] Optimize database queries
- [ ] Use CDN for static files
- [ ] Configure connection pooling
- [ ] Monitor response times

### Monitoring

- [ ] Set up error tracking (Sentry)
- [ ] Enable application logging
- [ ] Monitor database performance
- [ ] Track API metrics
- [ ] Set up uptime monitoring
- [ ] Configure alerts

### Backup & Recovery

- [ ] Daily database backups
- [ ] Test backup restoration
- [ ] Document recovery procedures
- [ ] Store backups off-site
- [ ] Document disaster recovery plan

---

## Environment Variables

### Backend (production)

```env
# Database
DATABASE_URL=mysql+pymysql://user:password@db-host:3306/complaint_system
DATABASE_POOL_SIZE=20
DATABASE_MAX_OVERFLOW=40

# AI/LLM
GROQ_API_KEY=gsk_your_production_key
LLM_MODEL=gemma2-9b-it

# Application
ENVIRONMENT=production
LOG_LEVEL=info
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# CORS
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# API
API_TITLE=CompliAI Production
API_VERSION=1.0.0
```

### Frontend (production)

```env
REACT_APP_API_URL=https://api.yourdomain.com
REACT_APP_ENV=production
REACT_APP_LOG_LEVEL=info
```

---

## Scaling Strategy

### Horizontal Scaling

1. **Add backend instances**
   - Load balance with nginx/HAProxy
   - Share database connection pool
   - Use Redis for caching (optional)

2. **Add frontend instances**
   - Serve static files from CDN
   - Load balance with nginx
   - Cache with CloudFlare

3. **Database scaling**
   - Read replicas for analytics
   - Connection pooling (20-40 connections)
   - Archiving old data

### Vertical Scaling

For single server deployment:
- Add CPU cores
- Increase RAM to 8GB+
- Use SSD storage
- Optimize database indexes

---

## Monitoring & Maintenance

### Daily Tasks

```bash
# Check service health
docker-compose ps

# Monitor logs
docker-compose logs --tail=100

# Check database size
docker-compose exec mysql \
  mysql -u user -p -e "SELECT table_name, ROUND(((data_length+index_length)/1024/1024),2) as size FROM information_schema.tables WHERE table_schema='complaint_system' ORDER BY size DESC;"
```

### Weekly Tasks

- Review error logs
- Check performance metrics
- Update dependencies
- Test backup restoration

### Monthly Tasks

- Security audit
- Performance optimization
- Database maintenance
- Update documentation

---

## Troubleshooting

### Services Won't Start

```bash
# Check logs
docker-compose logs backend
docker-compose logs frontend
docker-compose logs mysql

# Verify configuration
cat backend/.env

# Restart services
docker-compose restart
```

### Database Connection Issues

```bash
# Test connection
docker-compose exec backend \
  python -c "from sqlalchemy import create_engine; print('Connected')"

# Check database
docker-compose exec mysql \
  mysql -u root -p -e "SELECT 1"
```

### High Memory Usage

```bash
# Check container stats
docker stats

# Optimize if needed:
# - Reduce database pool size
# - Enable query caching
# - Clear old logs
```

### API Timeouts

- Increase timeout in nginx/proxy
- Optimize slow queries
- Add database indexes
- Scale database vertically

---

## SSL/HTTPS Setup

### Let's Encrypt with Docker

```bash
# Install Certbot
docker run --rm -v /etc/letsencrypt:/etc/letsencrypt \
  certbot/certbot certonly -d yourdomain.com

# Mount certificate to containers
# Add to docker-compose.yml:
volumes:
  - /etc/letsencrypt:/etc/letsencrypt:ro
```

### Self-signed Certificate

```bash
# Generate certificate
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365

# Use in nginx configuration
```

---

## Backup & Recovery

### Automated Backups

```bash
# Create backup script
cat > backup.sh << 'EOF'
#!/bin/bash
BACKUP_DIR="/backups/compliai"
DATE=$(date +%Y%m%d_%H%M%S)

# Backup database
docker-compose exec -T mysql \
  mysqldump -u root -p$DB_PASSWORD complaint_system > \
  $BACKUP_DIR/db_$DATE.sql

# Compress
gzip $BACKUP_DIR/db_$DATE.sql

# Keep only last 30 days
find $BACKUP_DIR -name "db_*.sql.gz" -mtime +30 -delete
EOF

# Add to crontab
0 2 * * * /path/to/backup.sh
```

### Recovery

```bash
# Restore from backup
docker-compose exec mysql \
  mysql -u root -p complaint_system < backup/db_YYYYMMDD.sql
```

---

## Performance Optimization

### Database

```sql
-- Add indexes for common queries
CREATE INDEX idx_complaint_type ON complaints(complaint_type);
CREATE INDEX idx_complaint_status ON complaints(status);
CREATE INDEX idx_created_at ON complaints(created_at);
```

### Application

- Enable response compression
- Implement pagination
- Use database connection pooling
- Cache frequently accessed data

### Frontend

- Code splitting with Vite
- Image optimization
- Lazy loading components
- Minimize bundle size

---

## Monitoring Tools

### Recommended

- **Error Tracking:** Sentry.io
- **Performance:** New Relic
- **Uptime:** Pingdom
- **Metrics:** Prometheus
- **Logging:** ELK Stack

### Basic Setup

```bash
# Simple health check endpoint
curl http://localhost:8000/health

# Response indicates system status
```

---

## Rollback Procedure

```bash
# If deployment fails:
docker-compose down

# Restore previous version
git checkout <previous-commit>

# Rebuild and restart
docker-compose up -d
```

---

## Getting Help

- Check `docs/SETUP_GUIDE.md`
- Review `docs/ARCHITECTURE.md`
- Check application logs: `docker-compose logs`
- Review error messages carefully

---

## Success Indicators

You'll know deployment is successful when:

✅ All services show "running" status  
✅ Backend responds to health check  
✅ Frontend loads in browser  
✅ Dashboard displays without errors  
✅ Can create test complaint  
✅ AI assessment completes  
✅ Logs show no errors  

---

## Next Steps

1. ✅ Deploy using docker-compose
2. ✅ Verify all services running
3. ✅ Test core functionality
4. ✅ Set up monitoring
5. ✅ Configure backups
6. ✅ Enable HTTPS
7. ✅ Train users
8. ✅ Go live!

**Deployment is now complete! 🚀**
