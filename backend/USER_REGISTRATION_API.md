# User Registration API Documentation

## Overview
The User Registration API provides endpoints for user authentication and management in the Islamic Platform.

## Base URL
```
http://localhost:8000/api/auth/
```

## Endpoints

### 1. User Registration
**POST** `/register/`

Register a new user account.

#### Request Body
```json
{
    "email": "user@example.com",
    "username": "username",
    "password": "password123",
    "confirm_password": "password123",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+1234567890"
}
```

#### Response (201 Created)
```json
{
    "success": true,
    "message": "User registered successfully.",
    "data": {
        "user": {
            "id": 2,
            "email": "user@example.com",
            "username": "username",
            "first_name": "John",
            "last_name": "Doe",
            "phone": "+1234567890",
            "role": "user",
            "status": "active",
            "avatar_url": null,
            "profile": {
                "user_email": "user@example.com",
                "user_full_name": "John Doe",
                "date_of_birth": null,
                "gender": "",
                "country": "",
                "city": "",
                "timezone": "UTC",
                "prayer_method": "MWL",
                "email_notifications": true,
                "push_notifications": true,
                "sms_notifications": false,
                "profile_visibility": "public",
                "show_email": false,
                "show_phone": false,
                "auto_play": false,
                "download_quality": "medium",
                "events_attended": 0,
                "audio_played": 0,
                "favorites_count": 0,
                "total_play_time": 0,
                "last_activity": "2025-08-04T16:59:33.681910Z",
                "created_at": "2025-08-04T16:59:33.681957Z",
                "updated_at": "2025-08-04T16:59:33.681970Z"
            },
            "created_at": "2025-08-04T16:59:33.676695Z",
            "updated_at": "2025-08-04T16:59:33.676717Z",
            "last_login_at": null
        },
        "tokens": {
            "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
            "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
        }
    }
}
```

### 2. User Login
**POST** `/login/`

Authenticate user and return access tokens.

#### Request Body
```json
{
    "email": "user@example.com",
    "password": "password123"
}
```

#### Response (200 OK)
```json
{
    "success": true,
    "message": "Login successful.",
    "data": {
        "user": {
            "id": 2,
            "email": "user@example.com",
            "username": "username",
            "first_name": "John",
            "last_name": "Doe",
            "phone": "+1234567890",
            "role": "user",
            "status": "active",
            "avatar_url": null,
            "profile": {
                // ... profile data
            },
            "created_at": "2025-08-04T16:59:33.676695Z",
            "updated_at": "2025-08-04T16:59:33.676717Z",
            "last_login_at": "2025-08-04T16:59:42.273645Z"
        },
        "tokens": {
            "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
            "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
        }
    }
}
```

### 3. Get Current User
**GET** `/me/`

Get current authenticated user information.

#### Headers
```
Authorization: Bearer <access_token>
```

#### Response (200 OK)
```json
{
    "success": true,
    "data": {
        "id": 2,
        "email": "user@example.com",
        "username": "username",
        "first_name": "John",
        "last_name": "Doe",
        "phone": "+1234567890",
        "role": "user",
        "status": "active",
        "avatar_url": null,
        "profile": {
            // ... profile data
        },
        "created_at": "2025-08-04T16:59:33.676695Z",
        "updated_at": "2025-08-04T16:59:33.676717Z",
        "last_login_at": "2025-08-04T16:59:42.273645Z"
    }
}
```

### 4. User Logout
**POST** `/logout/`

Logout user and blacklist refresh token.

#### Headers
```
Authorization: Bearer <access_token>
```

#### Request Body
```json
{
    "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### Response (200 OK)
```json
{
    "success": true,
    "message": "Logout successful."
}
```

### 5. Get User Activity
**GET** `/activity/`

Get user activity history.

#### Headers
```
Authorization: Bearer <access_token>
```

#### Response (200 OK)
```json
{
    "success": true,
    "data": [
        {
            "id": 2,
            "activity_type": "login",
            "description": "User logged in",
            "metadata": {
                "login_method": "api"
            },
            "ip_address": "127.0.0.1",
            "user_agent": "curl/8.6.0",
            "created_at": "2025-08-04T16:59:42.276629Z"
        },
        {
            "id": 1,
            "activity_type": "registration",
            "description": "User registered",
            "metadata": {
                "registration_method": "api"
            },
            "ip_address": "127.0.0.1",
            "user_agent": "curl/8.6.0",
            "created_at": "2025-08-04T16:59:33.684451Z"
        }
    ]
}
```

### 6. Update User Profile
**PUT** `/profile/`

Update user profile information.

#### Headers
```
Authorization: Bearer <access_token>
```

#### Request Body
```json
{
    "first_name": "Updated",
    "last_name": "Name",
    "phone": "+9876543210"
}
```

#### Response (200 OK)
```json
{
    "success": true,
    "message": "Profile updated successfully.",
    "data": {
        // ... updated user data
    }
}
```

### 7. Change Password
**POST** `/change-password/`

Change user password.

#### Headers
```
Authorization: Bearer <access_token>
```

#### Request Body
```json
{
    "old_password": "currentpassword",
    "new_password": "newpassword123",
    "confirm_password": "newpassword123"
}
```

#### Response (200 OK)
```json
{
    "success": true,
    "message": "Password changed successfully."
}
```

## Error Responses

### 400 Bad Request
```json
{
    "success": false,
    "message": "Invalid registration data.",
    "errors": {
        "email": ["A user with this email already exists."],
        "password": ["This password is too short."]
    }
}
```

### 401 Unauthorized
```json
{
    "success": false,
    "message": "Invalid credentials.",
    "errors": {
        "non_field_errors": ["Invalid email or password."]
    }
}
```

### 500 Internal Server Error
```json
{
    "success": false,
    "message": "Registration failed.",
    "error": "Error details"
}
```

## Authentication

The API uses JWT (JSON Web Tokens) for authentication:

1. **Access Token**: Used for API requests (expires in 1 hour)
2. **Refresh Token**: Used to get new access tokens (expires in 7 days)

Include the access token in the Authorization header:
```
Authorization: Bearer <access_token>
```

## Testing

### Using curl

1. **Register a new user:**
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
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

2. **Login:**
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }'
```

3. **Get current user:**
```bash
curl -X GET http://localhost:8000/api/auth/me/ \
  -H "Authorization: Bearer <access_token>"
```

## Features

- ✅ User registration with email and username
- ✅ Password validation and confirmation
- ✅ JWT token authentication
- ✅ User profile creation with Islamic preferences
- ✅ Activity tracking
- ✅ Profile management
- ✅ Password change functionality
- ✅ User logout with token blacklisting
- ✅ Comprehensive error handling
- ✅ Input validation and sanitization

## Next Steps

The user registration API is now fully functional. You can proceed to build other APIs such as:

1. Events API
2. Audio Management API
3. News & Announcements API
4. Prayer Times API
5. Analytics API
6. Notifications API
7. Payment/Booking API 