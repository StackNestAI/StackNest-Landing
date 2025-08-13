# Stacknest - Landing Page

## Overview

Stacknest is a marketing landing page for a software ecosystem that promotes multiple applications under one brand. The project presents itself as "One Nest. Infinite Stacks" - positioning as a hub for innovative apps with a flagship free tool. The site is designed to capture user interest and encourage email signups for their ecosystem of applications.

This is a simple, static frontend-only website built with vanilla HTML, CSS, and JavaScript, focused on presenting the brand and collecting user engagement through email subscriptions.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Static Website**: Pure HTML, CSS, and JavaScript with no build process or framework dependencies
- **Responsive Design**: Mobile-first approach with CSS media queries for cross-device compatibility
- **Component Structure**: Modular CSS with section-based organization (hero, navigation, apps, etc.)
- **Typography System**: Google Fonts integration using Inter and Poppins font families
- **Color System**: CSS custom properties (variables) for consistent color theming

### Design Patterns
- **Progressive Enhancement**: Core functionality works without JavaScript, enhanced with interactive features
- **CSS Grid/Flexbox**: Modern layout techniques for responsive design
- **Smooth Scrolling**: Enhanced user experience with animated section navigation
- **Mobile Navigation**: Hamburger menu pattern for mobile devices

### Interactive Features
- **Email Collection**: Form-based email subscription system (frontend only)
- **Smooth Navigation**: JavaScript-powered smooth scrolling between sections
- **App Cards**: Interactive cards with hover effects and external linking
- **Mobile Menu**: Toggle functionality for mobile navigation

### File Structure
- `index.html`: Main page structure and content
- `styles.css`: All styling including responsive design and animations
- `script.js`: Interactive functionality and form handling
- `assets/`: Directory for images and icons (referenced but not provided)

## External Dependencies

### Third-Party Services
- **Google Fonts**: Typography system using Inter and Poppins font families
- **Font Loading**: Preconnect optimization for performance

### Assets
- **Icons**: SVG icons for UI elements (chevron arrows, etc.)
- **Images**: Brand assets and visual elements stored in assets directory

### Potential Integrations
- **Email Service**: Backend integration needed for email form submission functionality
- **Analytics**: Ready for Google Analytics or similar tracking implementation
- **Domain/Hosting**: Static site ready for deployment on any web hosting service

Note: The current implementation includes form handling JavaScript but requires backend integration to actually process email subscriptions.