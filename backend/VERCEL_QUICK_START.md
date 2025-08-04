# Vercel Deployment - Quick Start Guide

## ⚠️ Important Limitations

**Vercel is not ideal for Django applications.** Consider these alternatives:
- **Railway** (Recommended) - Full Django support
- **Render** - Great for Django
- **Heroku** - Traditional choice
- **DigitalOcean** - Full control

## Quick Vercel Deployment

### Step 1: Install Vercel CLI
```bash
npm install -g vercel
```

### Step 2: Login to Vercel
```bash
vercel login
```

### Step 3: Deploy
```bash
cd backend
./deploy_vercel.sh
```

Or manually:
```bash
vercel --prod
```

### Step 4: Set Environment Variables

In your Vercel dashboard, add these environment variables:

**Required:**
```
SECRET_KEY=your-secret-key-here
DEBUG=False
DATABASE_URL=postgresql://user:password@host:port/database
ALLOWED_HOSTS=your-app-name.vercel.app
```

**Optional:**
```
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_STORAGE_BUCKET_NAME=your-bucket-name
STRIPE_PUBLISHABLE_KEY=your-stripe-key
STRIPE_SECRET_KEY=your-stripe-secret
```

### Step 5: Database Setup

1. **Create a PostgreSQL database:**
   - [Supabase](https://supabase.com) (Free tier)
   - [Railway](https://railway.app) (Free tier)
   - [Neon](https://neon.tech) (Free tier)

2. **Get your DATABASE_URL** and add it to Vercel environment variables

3. **Run migrations:**
   ```bash
   vercel env pull .env
   python manage.py migrate
   ```

### Step 6: Test Your API

Your API will be available at:
```
https://your-app-name.vercel.app/api/auth/register/
https://your-app-name.vercel.app/api/auth/login/
https://your-app-name.vercel.app/api/docs/
```

## What Won't Work on Vercel

❌ **File uploads** - No persistent file system  
❌ **Background tasks** - Celery won't work  
❌ **WebSockets** - Not supported  
❌ **Long-running requests** - 10-second limit  
❌ **Database connections** - Limited connections  

## Recommended Alternative: Railway

### Deploy to Railway (Recommended)

1. **Install Railway CLI:**
```bash
npm install -g @railway/cli
```

2. **Login and deploy:**
```bash
railway login
railway init
railway up
```

3. **Add PostgreSQL:**
```bash
railway add
# Select PostgreSQL
```

4. **Set environment variables:**
```bash
railway variables set SECRET_KEY=your-secret-key
railway variables set DEBUG=False
```

5. **Deploy:**
```bash
railway up
```

## Environment Variables Reference

### Required Variables:
```bash
SECRET_KEY=django-insecure-your-secret-key-here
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

## Testing Your Deployment

### Test Registration:
```bash
curl -X POST https://your-app-name.vercel.app/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "testpass123",
    "confirm_password": "testpass123",
    "first_name": "Test",
    "last_name": "User",
    "phone": "+1234567890"
  }'
```

### Test Login:
```bash
curl -X POST https://your-app-name.vercel.app/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }'
```

## Troubleshooting

### Common Issues:

1. **"Module not found" errors:**
   - Check `requirements.txt` includes all dependencies
   - Ensure `whitenoise` is included

2. **Database connection errors:**
   - Verify `DATABASE_URL` format
   - Check database is accessible
   - Run migrations: `python manage.py migrate`

3. **CORS errors:**
   - Update `CORS_ALLOWED_ORIGINS` in settings
   - Add your frontend domain

4. **Static files not loading:**
   - Run `python manage.py collectstatic`
   - Check `STATICFILES_STORAGE` configuration

## Next Steps

After deployment:

1. **Update your frontend** to use the new API URL
2. **Test all endpoints** thoroughly
3. **Set up monitoring** (Sentry, Uptime Robot)
4. **Configure backups** for your database
5. **Set up SSL/HTTPS** (automatic with Vercel)

## Support

- **Vercel Documentation:** https://vercel.com/docs
- **Django Deployment:** https://docs.djangoproject.com/en/4.2/howto/deployment/
- **Railway Documentation:** https://docs.railway.app

## Alternative Platforms

If Vercel doesn't meet your needs:

1. **Railway** - Best for Django (Free tier)
2. **Render** - Great Django support (Free tier)
3. **Heroku** - Traditional choice
4. **DigitalOcean** - Full control
5. **AWS/GCP** - Enterprise solutions 