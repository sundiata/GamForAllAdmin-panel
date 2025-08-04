# Islamic Platform Backend API

This is the Django REST API backend for the Islamic Platform, serving both the admin panel and user site.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- PostgreSQL (optional, SQLite for development)
- Redis (for Celery tasks)

### Installation

1. **Clone and navigate to backend**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Run the server**
```bash
python manage.py runserver
```

## 📁 Project Structure

```
backend/
├── islamic_platform/          # Main project settings
├── users/                     # User management
├── events/                    # Event management
├── audio/                     # Audio content management
├── news/                      # News & announcements
├── prayer_times/              # Prayer times
├── analytics/                 # Analytics & reporting
├── notifications/             # Notification system
├── payments/                  # Payment processing
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## 🔗 API Endpoints Overview

### Phase 1: Core Authentication & User Management
**Priority: HIGH** - Foundation for all other features

#### 1.1 Authentication APIs
- [ ] `POST /api/auth/register` - User registration
- [ ] `POST /api/auth/login` - User login
- [ ] `POST /api/auth/logout` - User logout
- [ ] `POST /api/auth/forgot-password` - Forgot password
- [ ] `POST /api/auth/reset-password` - Reset password
- [ ] `POST /api/auth/verify-email` - Email verification
- [ ] `GET /api/auth/me` - Get current user profile
- [ ] `POST /api/auth/refresh` - Refresh access token

#### 1.2 Admin Authentication
- [ ] `POST /api/admin/auth/login` - Admin login
- [ ] `POST /api/admin/auth/logout` - Admin logout
- [ ] `GET /api/admin/auth/me` - Get current admin user
- [ ] `POST /api/admin/auth/refresh` - Refresh admin token

#### 1.3 User Management (Admin)
- [ ] `GET /api/admin/users` - Get all users (with pagination, filtering, search)
- [ ] `GET /api/admin/users/:id` - Get user by ID
- [ ] `POST /api/admin/users` - Create new user
- [ ] `PUT /api/admin/users/:id` - Update user
- [ ] `DELETE /api/admin/users/:id` - Delete user
- [ ] `PATCH /api/admin/users/:id/status` - Update user status
- [ ] `PATCH /api/admin/users/:id/role` - Update user role

#### 1.4 User Profile (Public)
- [ ] `GET /api/users/profile` - Get current user profile
- [ ] `PUT /api/users/profile` - Update user profile
- [ ] `PUT /api/users/password` - Change password
- [ ] `PUT /api/users/preferences` - Update user preferences

### Phase 2: Content Management
**Priority: HIGH** - Core platform content

#### 2.1 News & Announcements
- [ ] `GET /api/news` - Get published articles (public)
- [ ] `GET /api/news/:id` - Get article by ID (public)
- [ ] `GET /api/news/featured` - Get featured articles
- [ ] `GET /api/news/breaking` - Get breaking news
- [ ] `GET /api/admin/news` - Get all articles (admin)
- [ ] `POST /api/admin/news` - Create new article (admin)
- [ ] `PUT /api/admin/news/:id` - Update article (admin)
- [ ] `DELETE /api/admin/news/:id` - Delete article (admin)
- [ ] `PATCH /api/admin/news/:id/publish` - Publish article (admin)

#### 2.2 Prayer Times
- [ ] `GET /api/prayer-times` - Get current prayer times (public)
- [ ] `GET /api/prayer-times/today` - Get today's prayer times
- [ ] `GET /api/prayer-times/date/:date` - Get prayer times for specific date
- [ ] `GET /api/admin/prayer-times` - Get all prayer times (admin)
- [ ] `POST /api/admin/prayer-times` - Create prayer time entry (admin)
- [ ] `PUT /api/admin/prayer-times/:id` - Update prayer time (admin)
- [ ] `DELETE /api/admin/prayer-times/:id` - Delete prayer time (admin)

### Phase 3: Event Management
**Priority: HIGH** - Core business functionality

#### 3.1 Events (Public)
- [ ] `GET /api/events` - Get published events (public)
- [ ] `GET /api/events/:id` - Get event by ID (public)
- [ ] `GET /api/events/featured` - Get featured events
- [ ] `GET /api/events/upcoming` - Get upcoming events
- [ ] `GET /api/events/search` - Search events

#### 3.2 Events (Admin)
- [ ] `GET /api/admin/events` - Get all events (admin)
- [ ] `POST /api/admin/events` - Create new event (admin)
- [ ] `PUT /api/admin/events/:id` - Update event (admin)
- [ ] `DELETE /api/admin/events/:id` - Delete event (admin)
- [ ] `PATCH /api/admin/events/:id/status` - Update event status (admin)

#### 3.3 Event Bookings
- [ ] `POST /api/events/:id/book` - Book event (public)
- [ ] `GET /api/bookings/:id` - Get booking by ID
- [ ] `PATCH /api/bookings/:id/status` - Update booking status
- [ ] `POST /api/bookings/:id/cancel` - Cancel booking
- [ ] `GET /api/bookings/qr/:id` - Get booking QR code

### Phase 4: Audio Management
**Priority: MEDIUM** - Content delivery

#### 4.1 Audio Albums (Public)
- [ ] `GET /api/audio/albums` - Get published albums (public)
- [ ] `GET /api/audio/albums/:id` - Get album by ID (public)
- [ ] `GET /api/audio/albums/featured` - Get featured albums
- [ ] `GET /api/audio/albums/category/:categoryId` - Get albums by category

#### 4.2 Audio Albums (Admin)
- [ ] `GET /api/admin/audio/albums` - Get all albums (admin)
- [ ] `POST /api/admin/audio/albums` - Create new album (admin)
- [ ] `PUT /api/admin/audio/albums/:id` - Update album (admin)
- [ ] `DELETE /api/admin/audio/albums/:id` - Delete album (admin)

#### 4.3 Audio Tracks (Public)
- [ ] `GET /api/audio/tracks` - Get published tracks (public)
- [ ] `GET /api/audio/tracks/:id` - Get track by ID (public)
- [ ] `GET /api/audio/albums/:id/tracks` - Get tracks for album (public)
- [ ] `GET /api/audio/tracks/featured` - Get featured tracks

#### 4.4 Audio Tracks (Admin)
- [ ] `GET /api/admin/audio/tracks` - Get all tracks (admin)
- [ ] `POST /api/admin/audio/tracks` - Create new track (admin)
- [ ] `PUT /api/admin/audio/tracks/:id` - Update track (admin)
- [ ] `DELETE /api/admin/audio/tracks/:id` - Delete track (admin)

#### 4.5 Audio File Management
- [ ] `POST /api/admin/audio/upload` - Upload audio file (admin)
- [ ] `GET /api/audio/files/:id/stream` - Stream audio file (public)
- [ ] `GET /api/audio/files/:id/download` - Download audio file (public)

#### 4.6 Audio User Interactions
- [ ] `POST /api/audio/tracks/:id/play` - Record track play
- [ ] `POST /api/audio/tracks/:id/like` - Like/unlike track
- [ ] `POST /api/audio/tracks/:id/download` - Record download
- [ ] `POST /api/audio/tracks/:id/rate` - Rate track

### Phase 5: Payment & Booking System
**Priority: HIGH** - Revenue generation

#### 5.1 Payment Processing
- [ ] `POST /api/payments/create-intent` - Create payment intent
- [ ] `POST /api/payments/confirm` - Confirm payment
- [ ] `POST /api/payments/refund` - Process refund
- [ ] `GET /api/payments/history` - Get payment history
- [ ] `GET /api/payments/:id` - Get payment details

#### 5.2 Booking Management
- [ ] `POST /api/bookings` - Create booking
- [ ] `GET /api/bookings/:id` - Get booking details
- `PATCH /api/bookings/:id/cancel` - Cancel booking
- `GET /api/bookings/:id/qr` - Get booking QR code
- `POST /api/bookings/:id/verify` - Verify booking QR code

### Phase 6: Analytics & Reporting
**Priority: MEDIUM** - Business intelligence

#### 6.1 Dashboard Data (Admin)
- [ ] `GET /api/admin/dashboard/overview` - Get dashboard overview statistics
- [ ] `GET /api/admin/dashboard/quick-stats` - Get quick statistics
- [ ] `GET /api/admin/dashboard/recent-activity` - Get recent activity
- [ ] `GET /api/admin/dashboard/charts` - Get chart data

#### 6.2 Analytics (Admin)
- [ ] `GET /api/admin/analytics/users` - Get user analytics
- [ ] `GET /api/admin/analytics/events` - Get event analytics
- [ ] `GET /api/admin/analytics/audio` - Get audio analytics
- [ ] `GET /api/admin/analytics/content` - Get content analytics
- [ ] `GET /api/admin/analytics/revenue` - Get revenue analytics

#### 6.3 Reports (Admin)
- [ ] `GET /api/admin/analytics/reports/users` - Generate user reports
- [ ] `GET /api/admin/analytics/reports/events` - Generate event reports
- [ ] `GET /api/admin/analytics/reports/audio` - Generate audio reports
- [ ] `GET /api/admin/analytics/reports/revenue` - Generate revenue reports
- [ ] `POST /api/admin/analytics/reports/export` - Export analytics data

### Phase 7: Notification System
**Priority: MEDIUM** - User engagement

#### 7.1 Notifications (Admin)
- [ ] `GET /api/admin/notifications` - Get all notifications (admin)
- [ ] `POST /api/admin/notifications` - Create notification (admin)
- [ ] `PUT /api/admin/notifications/:id` - Update notification (admin)
- [ ] `DELETE /api/admin/notifications/:id` - Delete notification (admin)
- [ ] `POST /api/admin/notifications/:id/send` - Send notification (admin)

#### 7.2 Notifications (Public)
- [ ] `GET /api/notifications` - Get user notifications
- [ ] `GET /api/notifications/unread` - Get unread notifications
- [ ] `PATCH /api/notifications/:id/read` - Mark notification as read
- [ ] `PATCH /api/notifications/read-all` - Mark all notifications as read
- [ ] `PUT /api/notifications/preferences` - Update notification preferences

### Phase 8: System Configuration
**Priority: LOW** - Platform administration

#### 8.1 Settings (Admin)
- [ ] `GET /api/admin/settings` - Get all system settings
- [ ] `PUT /api/admin/settings` - Update system settings
- [ ] `GET /api/admin/settings/site` - Get site configuration
- [ ] `PUT /api/admin/settings/site` - Update site configuration
- [ ] `GET /api/admin/settings/email` - Get email configuration
- [ ] `PUT /api/admin/settings/email` - Update email configuration

#### 8.2 System Health (Admin)
- [ ] `GET /api/admin/system/health` - Get system health status
- [ ] `GET /api/admin/system/alerts` - Get system alerts
- [ ] `GET /api/admin/system/logs` - Get system logs
- [ ] `POST /api/admin/system/backup` - Create system backup
- [ ] `POST /api/admin/system/restore` - Restore system from backup

### Phase 9: Utility & Support APIs
**Priority: LOW** - Platform utilities

#### 9.1 File Upload
- [ ] `POST /api/admin/upload/image` - Upload image files (admin)
- [ ] `POST /api/admin/upload/audio` - Upload audio files (admin)
- [ ] `POST /api/admin/upload/document` - Upload document files (admin)
- [ ] `DELETE /api/admin/upload/:id` - Delete uploaded file (admin)

#### 9.2 Search
- [ ] `GET /api/search` - Global search across all content types
- [ ] `GET /api/search/events` - Search events
- [ ] `GET /api/search/audio` - Search audio content
- [ ] `GET /api/search/news` - Search news articles

#### 9.3 User Interactions
- [ ] `POST /api/favorites/events/:id` - Add/remove event from favorites
- [ ] `POST /api/favorites/audio/:id` - Add/remove audio from favorites
- [ ] `GET /api/favorites/events` - Get favorite events
- [ ] `GET /api/favorites/audio` - Get favorite audio

#### 9.4 Utility APIs
- [ ] `GET /api/common/countries` - Get list of countries
- [ ] `GET /api/common/timezones` - Get list of timezones
- [ ] `GET /api/common/languages` - Get list of languages
- [ ] `POST /api/common/validate-email` - Validate email format
- [ ] `POST /api/common/validate-phone` - Validate phone number

## 🛠 Development Workflow

### 1. Setup Development Environment
```bash
# Install dependencies
pip install -r requirements.txt

# Set up database
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### 2. API Documentation
- Swagger UI: `http://localhost:8000/api/docs/`
- ReDoc: `http://localhost:8000/api/redoc/`

### 3. Testing
```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test users
python manage.py test events
```

### 4. Code Quality
```bash
# Install development dependencies
pip install black flake8 isort

# Format code
black .
isort .

# Check code quality
flake8 .
```

## 📋 Development Checklist

### Phase 1: Authentication & User Management
- [ ] Set up JWT authentication
- [ ] Create user models and serializers
- [ ] Implement user registration and login
- [ ] Add password reset functionality
- [ ] Create admin user management
- [ ] Add user profile management

### Phase 2: Content Management
- [ ] Create news models and serializers
- [ ] Implement news CRUD operations
- [ ] Add prayer times models and APIs
- [ ] Implement prayer time calculation
- [ ] Add content categorization

### Phase 3: Event Management
- [ ] Create event models and serializers
- [ ] Implement event CRUD operations
- [ ] Add event booking system
- [ ] Implement QR code generation
- [ ] Add event categories and filtering

### Phase 4: Audio Management
- [ ] Create audio models and serializers
- [ ] Implement audio file upload
- [ ] Add audio streaming functionality
- [ ] Implement audio categorization
- [ ] Add user interaction tracking

### Phase 5: Payment System
- [ ] Integrate Stripe payment processing
- [ ] Implement booking payment flow
- [ ] Add payment webhooks
- [ ] Create refund functionality
- [ ] Add payment history tracking

### Phase 6: Analytics
- [ ] Set up analytics tracking
- [ ] Implement dashboard data collection
- [ ] Create reporting functionality
- [ ] Add data export capabilities
- [ ] Implement real-time analytics

### Phase 7: Notifications
- [ ] Set up notification system
- [ ] Implement push notifications
- [ ] Add email notifications
- [ ] Create notification preferences
- [ ] Add notification templates

### Phase 8: System Configuration
- [ ] Create settings management
- [ ] Implement system health monitoring
- [ ] Add backup and restore functionality
- [ ] Create system logs
- [ ] Add performance monitoring

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=islamic_platform
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# AWS S3 (for production)
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_STORAGE_BUCKET_NAME=your-bucket-name
AWS_S3_REGION_NAME=us-east-1

# Stripe
STRIPE_PUBLISHABLE_KEY=your-publishable-key
STRIPE_SECRET_KEY=your-secret-key
STRIPE_WEBHOOK_SECRET=your-webhook-secret

# Redis
REDIS_URL=redis://localhost:6379/0
```

## 🚀 Deployment

### Production Checklist
- [ ] Set `DEBUG=False`
- [ ] Configure production database (PostgreSQL)
- [ ] Set up AWS S3 for file storage
- [ ] Configure email settings
- [ ] Set up Redis for caching
- [ ] Configure Celery for background tasks
- [ ] Set up monitoring and logging
- [ ] Configure SSL certificates
- [ ] Set up backup strategy

### Docker Deployment
```bash
# Build and run with Docker
docker-compose up --build
```

## 📚 API Documentation

Each API endpoint includes:
- **URL**: The endpoint URL
- **Method**: HTTP method (GET, POST, PUT, DELETE, PATCH)
- **Authentication**: Required authentication level
- **Parameters**: Request parameters and body
- **Response**: Expected response format
- **Status Codes**: Possible HTTP status codes

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Contact: support@islamicplatform.com
- Documentation: https://docs.islamicplatform.com 