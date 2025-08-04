# Islamic Audio & Events Platform

A beautiful and dynamic web application for Islamic audio content and event booking with QR code generation.

## 🌟 Features

### 🏠 Home Page
- **Daily Prayer Times**: Display current prayer times with beautiful UI
- **Welcome Message**: Islamic greeting with spiritual context
- **Featured Content**: Quick access to audio and events
- **Responsive Design**: Beautiful gradient background with glassmorphism effects

### 🎵 Audio Player
- **Islamic Audio Categories**: Salah, Quran, Dua, and Nasheed
- **Track Management**: Play, pause, and control audio tracks
- **Category Filtering**: Filter tracks by type
- **Download & Favorites**: Save and download audio files
- **Modern Player UI**: Beautiful controls with progress bar

### 📅 Events & Booking
- **Event Listings**: Browse Islamic events and conferences
- **Booking System**: Complete booking flow with form validation
- **Payment Integration**: Secure payment processing
- **QR Code Generation**: Unique QR codes for event entry
- **Download QR**: Save QR codes for offline access

### 👤 User Profile
- **User Statistics**: Track events attended, audio played, favorites
- **Account Management**: Settings, privacy, and preferences
- **Booking History**: View past and upcoming bookings
- **Personal Dashboard**: Comprehensive user overview

### 📱 Mobile-First Design
- **Bottom Navigation**: Easy thumb navigation
- **Responsive Layout**: Works perfectly on all devices
- **Touch-Friendly**: Optimized for mobile interaction
- **Beautiful Animations**: Smooth transitions and hover effects

## 🚀 Technology Stack

- **React 18** with TypeScript
- **React Router** for navigation
- **Styled Components** for styling
- **Lucide React** for beautiful icons
- **QRCode.react** for QR code generation
- **Modern CSS** with glassmorphism effects

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd user_site
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm start
   ```

4. **Open your browser**
   Navigate to `http://localhost:3000`

## 🎨 Design Features

### Color Scheme
- **Primary Gradient**: Purple to blue gradient (#667eea to #764ba2)
- **Glassmorphism**: Translucent cards with backdrop blur
- **White Text**: High contrast for readability
- **Accent Colors**: Green for success, red for logout

### Typography
- **Inter Font**: Modern, clean, and highly readable
- **Responsive Sizing**: Scales beautifully across devices
- **Weight Variations**: 300-700 for hierarchy

### Animations
- **Hover Effects**: Subtle lift and color changes
- **Smooth Transitions**: 300ms ease transitions
- **Loading States**: Beautiful loading animations
- **Page Transitions**: Fade in/out effects

## 📱 Navigation

The app features a beautiful bottom navigation with four main sections:

1. **🏠 Home**: Daily prayer times and featured content
2. **🎵 Audio**: Islamic audio player with categories
3. **📅 Events**: Event booking with QR codes
4. **👤 Profile**: User account and settings

## 🔧 Customization

### Adding New Audio Tracks
```typescript
const newTrack = {
  id: 'unique-id',
  title: 'Track Title',
  artist: 'Artist Name',
  duration: '3:45',
  category: 'salah' | 'quran' | 'dua' | 'nasheed',
  audioUrl: 'audio-file-url',
  coverImage: '🎵',
};
```

### Adding New Events
```typescript
const newEvent = {
  id: 'event-id',
  title: 'Event Title',
  description: 'Event description',
  date: 'March 15, 2024',
  time: '9:00 AM - 6:00 PM',
  location: 'Event Location',
  capacity: 200,
  price: 25,
  image: '🕌',
};
```

## 🎯 Key Features

### QR Code Generation
- Unique booking IDs for each reservation
- QR codes contain booking details
- Downloadable for offline access
- Secure and tamper-proof

### Audio Player
- Context-based audio management
- Play/pause functionality
- Progress tracking
- Volume control
- Category filtering

### Event Booking
- Complete booking flow
- Form validation
- Payment processing simulation
- QR code generation
- Booking confirmation

## 🌐 Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 📄 License

This project is licensed under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For support and questions, please contact the development team.

---

**Built with ❤️ for the Islamic community** 