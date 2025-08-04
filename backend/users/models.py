from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    """
    Custom User model for the Islamic Platform
    """
    ROLE_CHOICES = [
        ('user', 'User'),
        ('moderator', 'Moderator'),
        ('admin', 'Admin'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended'),
    ]
    
    # Override email to be unique and required
    email = models.EmailField(_('email address'), unique=True)
    
    # Additional fields
    phone = models.CharField(max_length=20, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    
    # User preferences
    preferences = models.JSONField(default=dict, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_login_at = models.DateTimeField(blank=True, null=True)
    
    # Override username to use email
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    class Meta:
        verbose_name = _('user')
        verbose_name_plural = _('users')
        db_table = 'users'
    
    def __str__(self):
        return self.email
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.email
    
    def get_avatar_url(self):
        if self.avatar:
            return self.avatar.url
        return None


class UserProfile(models.Model):
    """
    Extended user profile information
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    
    # Personal Information
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=[
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ], blank=True)
    
    # Location
    country = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)
    timezone = models.CharField(max_length=50, default='UTC')
    
    # Islamic Preferences
    prayer_method = models.CharField(max_length=20, choices=[
        ('MWL', 'Muslim World League'),
        ('ISNA', 'Islamic Society of North America'),
        ('Egypt', 'Egyptian General Authority'),
        ('Makkah', 'Umm Al-Qura University, Makkah'),
        ('Karachi', 'University of Islamic Sciences, Karachi'),
        ('Tehran', 'Institute of Geophysics, Tehran'),
        ('Jafari', 'Shia Ithna Ashari'),
    ], default='MWL')
    
    # Notification Preferences
    email_notifications = models.BooleanField(default=True)
    push_notifications = models.BooleanField(default=True)
    sms_notifications = models.BooleanField(default=False)
    
    # Privacy Settings
    profile_visibility = models.CharField(max_length=20, choices=[
        ('public', 'Public'),
        ('private', 'Private'),
        ('friends', 'Friends Only'),
    ], default='public')
    show_email = models.BooleanField(default=False)
    show_phone = models.BooleanField(default=False)
    
    # Audio Preferences
    auto_play = models.BooleanField(default=False)
    download_quality = models.CharField(max_length=10, choices=[
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ], default='medium')
    
    # Statistics
    events_attended = models.PositiveIntegerField(default=0)
    audio_played = models.PositiveIntegerField(default=0)
    favorites_count = models.PositiveIntegerField(default=0)
    total_play_time = models.PositiveIntegerField(default=0)  # in minutes
    last_activity = models.DateTimeField(auto_now=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_profiles'
    
    def __str__(self):
        return f"Profile for {self.user.email}"
    
    def update_activity(self):
        """Update last activity timestamp"""
        self.last_activity = models.DateTimeField(auto_now=True)
        self.save(update_fields=['last_activity'])


class UserActivity(models.Model):
    """
    Track user activities for analytics
    """
    ACTIVITY_TYPES = [
        ('login', 'Login'),
        ('logout', 'Logout'),
        ('event_view', 'Event View'),
        ('event_book', 'Event Booking'),
        ('audio_play', 'Audio Play'),
        ('audio_download', 'Audio Download'),
        ('news_view', 'News View'),
        ('profile_update', 'Profile Update'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    description = models.TextField(blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'user_activities'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.activity_type} - {self.created_at}"
