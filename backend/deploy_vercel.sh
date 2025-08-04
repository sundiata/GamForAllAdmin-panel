#!/bin/bash

echo "🚀 Deploying Django Backend to Vercel..."

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found. Installing..."
    npm install -g vercel
fi

# Check if user is logged in
if ! vercel whoami &> /dev/null; then
    echo "🔐 Please login to Vercel..."
    vercel login
fi

# Create .env file for local testing
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cat > .env << EOF
SECRET_KEY=django-insecure-your-secret-key-here
DEBUG=False
DATABASE_URL=your-postgresql-url-here
ALLOWED_HOSTS=localhost,127.0.0.1,.vercel.app
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
AWS_STORAGE_BUCKET_NAME=your-bucket-name
STRIPE_PUBLISHABLE_KEY=your-stripe-key
STRIPE_SECRET_KEY=your-stripe-secret
REDIS_URL=redis://localhost:6379/0
EOF
    echo "⚠️  Please update .env file with your actual values"
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Collect static files
echo "🗂️  Collecting static files..."
python manage.py collectstatic --noinput

# Run migrations locally (if database is available)
echo "🗄️  Running migrations..."
python manage.py migrate

# Deploy to Vercel
echo "🚀 Deploying to Vercel..."
vercel --prod

echo "✅ Deployment completed!"
echo "📋 Next steps:"
echo "1. Set environment variables in Vercel dashboard"
echo "2. Configure your database (PostgreSQL recommended)"
echo "3. Update CORS settings with your frontend domain"
echo "4. Test your API endpoints"
echo ""
echo "🔗 Your API will be available at: https://your-app-name.vercel.app"
echo "📚 See DEPLOYMENT_GUIDE.md for detailed instructions" 