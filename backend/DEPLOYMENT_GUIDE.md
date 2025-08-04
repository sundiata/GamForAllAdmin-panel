# Django Backend Deployment Guide

## ⚠️ Important: Vercel Limitations

**Vercel is primarily designed for serverless functions and static sites, not traditional Django applications.** While it's possible to deploy Django on Vercel, there are significant limitations:

### Vercel Limitations:
- ❌ **No persistent file system** - File uploads won't work
- ❌ **No background tasks** - Celery won't work
- ❌ **Cold starts** - First request can be slow
- ❌ **Limited execution time** - 10 seconds max per request
- ❌ **No WebSocket support**
- ❌ **Database connection limits**

## Option 1: Vercel Deployment (Limited)

### Prerequisites:
1. Install Vercel CLI:
```bash
npm install -g vercel
```

2. Create a Vercel account at https://vercel.com

### Deployment Steps:

1. **Login to Vercel:**
```bash
vercel login
```

2. **Deploy to Vercel:**
```bash
cd backend
vercel
```

3. **Set Environment Variables in Vercel Dashboard:**
```bash
# Required
SECRET_KEY=your-secret-key-here
DEBUG=False
DATABASE_URL=your-postgresql-url

# Optional
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_STORAGE_BUCKET_NAME=your-bucket-name
STRIPE_PUBLISHABLE_KEY=your-stripe-key
STRIPE_SECRET_KEY=your-stripe-secret
```

4. **Database Setup:**
   - Use a PostgreSQL service (Supabase, Railway, Neon, etc.)
   - Add the DATABASE_URL to Vercel environment variables
   - Run migrations: `python manage.py migrate`

### Vercel Configuration Files:

- `vercel.json` - Vercel configuration
- `requirements.txt` - Python dependencies
- `build_files.sh` - Build script

## Option 2: Recommended Alternatives

### 1. Railway (Recommended for Django)

**Advantages:**
- ✅ Full Django support
- ✅ PostgreSQL included
- ✅ Background tasks support
- ✅ File uploads work
- ✅ Easy deployment
- ✅ Free tier available

**Deployment:**
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login to Railway
railway login

# Initialize project
railway init

# Deploy
railway up
```

### 2. Render

**Advantages:**
- ✅ Full Django support
- ✅ PostgreSQL included
- ✅ Background tasks support
- ✅ File uploads work
- ✅ Free tier available

**Deployment:**
1. Connect your GitHub repository
2. Choose "Web Service"
3. Set build command: `pip install -r requirements.txt && python manage.py migrate`
4. Set start command: `gunicorn islamic_platform.wsgi:application`

### 3. Heroku

**Advantages:**
- ✅ Full Django support
- ✅ PostgreSQL included
- ✅ Background tasks support
- ✅ File uploads work
- ✅ Extensive add-ons

**Deployment:**
```bash
# Install Heroku CLI
# Create Heroku app
heroku create your-app-name

# Add PostgreSQL
heroku addons:create heroku-postgresql:mini

# Deploy
git push heroku main

# Run migrations
heroku run python manage.py migrate
```

### 4. DigitalOcean App Platform

**Advantages:**
- ✅ Full Django support
- ✅ Managed databases
- ✅ Background tasks support
- ✅ File uploads work
- ✅ Good performance

## Option 3: VPS Deployment (Full Control)

### Using Ubuntu Server:

1. **Server Setup:**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python, Nginx, PostgreSQL
sudo apt install python3 python3-pip nginx postgresql postgresql-contrib

# Install Redis (for Celery)
sudo apt install redis-server
```

2. **Application Setup:**
```bash

git clone your-repo-url
cd your-project


python3 -m venv venv
source venv/bin/activate


pip install -r requirements.txt

# Configure PostgreSQL
sudo -u postgres createdb islamic_platform
sudo -u postgres createuser django_user
```

3. **Gunicorn Setup:**
```bash
# Install Gunicorn
pip install gunicorn

# Create systemd service
sudo nano /etc/systemd/system/islamic-platform.service
```

4. **Nginx Configuration:**
```bash
sudo nano /etc/nginx/sites-available/islamic-platform
```

## Environment Variables Setup

### Required Variables:
```bash
SECRET_KEY=your-secret-key-here
DEBUG=False
DATABASE_URL=postgresql://user:password@host:port/database
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
```

### Optional Variables:
```bash
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_STORAGE_BUCKET_NAME=your-bucket-name
STRIPE_PUBLISHABLE_KEY=your-stripe-key
STRIPE_SECRET_KEY=your-stripe-secret
REDIS_URL=redis://localhost:6379/0
```

## Database Setup

### PostgreSQL (Recommended):

1. **Local Development:**
```bash
# Install PostgreSQL
sudo apt install postgresql postgresql-contrib

# Create database
sudo -u postgres createdb islamic_platform
sudo -u postgres createuser django_user
sudo -u postgres psql -c "ALTER USER django_user WITH PASSWORD 'your_password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE islamic_platform TO django_user;"
```

2. **Production:**
- Use managed PostgreSQL services:
  - Supabase (Free tier available)
  - Railway PostgreSQL
  - Neon (Free tier available)
  - Heroku Postgres
  - DigitalOcean Managed Databases

## File Storage Setup

### AWS S3 (Recommended):

1. **Create S3 Bucket:**
```bash
# Install AWS CLI
pip install awscli

# Configure AWS
aws configure
```

2. **Update Settings:**
```python
# In settings.py
AWS_ACCESS_KEY_ID = config('AWS_ACCESS_KEY_ID')
AWS_SECRET_ACCESS_KEY = config('AWS_SECRET_ACCESS_KEY')
AWS_STORAGE_BUCKET_NAME = config('AWS_STORAGE_BUCKET_NAME')
AWS_S3_REGION_NAME = config('AWS_S3_REGION_NAME', default='us-east-1')
```

## SSL/HTTPS Setup

### Using Let's Encrypt:

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot --nginx -d your-domain.com -d www.your-domain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

## Monitoring and Logging

### Application Monitoring:
- **Sentry** - Error tracking
- **New Relic** - Performance monitoring
- **LogRocket** - User session replay

### Server Monitoring:
- **Uptime Robot** - Uptime monitoring
- **Pingdom** - Performance monitoring
- **Datadog** - Comprehensive monitoring

## Backup Strategy

### Database Backups:
```bash
# Automated backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump $DATABASE_URL > backup_$DATE.sql
aws s3 cp backup_$DATE.sql s3://your-backup-bucket/
```

### File Backups:
```bash
# Backup media files
aws s3 sync /path/to/media/ s3://your-backup-bucket/media/
```

## Performance Optimization

### Django Optimizations:
```python
# In settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}

# Database optimizations
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'islamic_platform',
        'CONN_MAX_AGE': 600,
        'OPTIONS': {
            'MAX_CONNS': 20,
        },
    }
}
```

### Nginx Optimizations:
```nginx
# In nginx.conf
gzip on;
gzip_vary on;
gzip_min_length 1024;
gzip_types text/plain text/css text/xml text/javascript application/javascript application/xml+rss application/json;
```

## Security Checklist

- [ ] Set `DEBUG=False` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Enable HTTPS/SSL
- [ ] Set up proper CORS settings
- [ ] Use environment variables for secrets
- [ ] Regular security updates
- [ ] Database backups
- [ ] Monitor logs for suspicious activity

## Recommended Deployment Stack

### For Production:
1. **Platform:** Railway or Render
2. **Database:** PostgreSQL (managed)
3. **File Storage:** AWS S3
4. **Cache:** Redis
5. **CDN:** Cloudflare
6. **Monitoring:** Sentry + Uptime Robot

### For Development:
1. **Platform:** Local development
2. **Database:** SQLite (dev) / PostgreSQL (staging)
3. **File Storage:** Local files
4. **Cache:** Redis (optional)

## Quick Start Commands

### Railway Deployment:
```bash
npm install -g @railway/cli
railway login
railway init
railway up
```

### Render Deployment:
1. Connect GitHub repo
2. Choose "Web Service"
3. Build: `pip install -r requirements.txt && python manage.py migrate`
4. Start: `gunicorn islamic_platform.wsgi:application`

### Heroku Deployment:
```bash
heroku create your-app-name
heroku addons:create heroku-postgresql:mini
git push heroku main
heroku run python manage.py migrate
```

## Troubleshooting

### Common Issues:

1. **Static files not loading:**
   - Run `python manage.py collectstatic`
   - Configure `STATICFILES_STORAGE`

2. **Database connection errors:**
   - Check `DATABASE_URL` format
   - Verify database credentials
   - Run migrations: `python manage.py migrate`

3. **CORS errors:**
   - Update `CORS_ALLOWED_ORIGINS` with your frontend domain
   - Check `CORS_ALLOW_CREDENTIALS` setting

4. **File upload issues:**
   - Configure AWS S3 or use local storage
   - Check file permissions
   - Verify `MEDIA_ROOT` and `MEDIA_URL`

## Support

For deployment issues:
1. Check platform-specific documentation
2. Review Django deployment checklist
3. Monitor application logs
4. Test locally before deploying 