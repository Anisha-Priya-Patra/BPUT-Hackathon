# SkillLink - AI Resume & Job Connector

## Project Overview
SkillLink is a comprehensive Flask-based web application that helps blue-collar workers create professional resumes and find job opportunities using AI-powered conversational interfaces. The platform also enables employers to post jobs and discover qualified candidates through intelligent matching algorithms.

## Core Features

### Worker Features
- **Conversational Resume Builder**: Gemini AI-powered chat interface that guides workers through resume creation in English or Hindi
- **Voice Input**: Web Speech API integration for hands-free interaction
- **AI Skill Extraction**: Automatically categorizes skills into Technical, Soft Skills, and Tools/Equipment
- **ATS-Optimized Resume Generation**: Creates professional, single-page resumes with PDF export
- **Smart Job Matching**: AI-powered job recommendations with 1-10 scoring based on skills, experience, and location
- **Job Applications**: Direct application submission within the platform

### Employer Features
- **Job Posting**: Easy-to-use interface for posting job opportunities
- **AI Candidate Matching**: Intelligent candidate discovery with match scores and reasoning
- **Dashboard**: View all posted jobs and application statistics
- **Candidate Management**: Browse matched candidates with detailed profiles

## Technical Stack

### Backend
- Flask 3.0.0 - Web framework
- SQLAlchemy 2.0.23 - Database ORM
- Google Gemini AI (gemini-2.5-flash, gemini-2.5-pro) - Conversational AI and matching
- SQLite - Database
- ReportLab 4.0.7 - PDF generation
- Bleach 6.1.0 - Input sanitization

### Frontend
- Jinja2 - Template engine
- Vanilla JavaScript - Voice input, chat interface, form handling
- Custom CSS - Responsive design for mobile and desktop
- Web Speech API - Voice recognition

## Project Structure
```
skilllink/
├── app.py                      # Main Flask application with all routes
├── config.py                   # Application configuration
├── models/                     # Database models
│   ├── database.py            # DB initialization and session management
│   ├── user.py                # Worker profile model
│   ├── organization.py        # Employer model
│   ├── job.py                 # Job listing model
│   └── application.py         # Job application model
├── utils/                      # AI and utility modules
│   ├── ai_assistant.py        # Gemini conversational assistant
│   ├── skill_extractor.py     # AI skill categorization
│   ├── job_matcher.py         # AI job matching algorithm
│   ├── resume_generator.py    # ATS resume content generation
│   ├── pdf_generator.py       # PDF export functionality
│   ├── validators.py          # Input validation and sanitization
│   └── translator.py          # Multilingual translation
├── templates/                  # HTML templates
│   ├── base.html              # Base template with navbar and footer
│   ├── index.html             # Landing page
│   ├── worker/                # Worker journey templates
│   │   ├── chat.html          # Conversational interface
│   │   ├── resume_preview.html
│   │   └── jobs.html
│   └── employer/              # Employer journey templates
│       ├── dashboard.html
│       ├── post_job.html
│       └── matches.html
└── static/                     # Static assets
    ├── css/style.css          # Responsive styling
    ├── js/
    │   ├── voice.js           # Voice input handling
    │   ├── chat.js            # Chat interface logic
    │   └── validation.js      # Form validation
    └── resumes/               # Generated PDF resumes
```

## Database Schema

### Users Table
- Stores worker profiles with skills, experience, and resume data
- JSON fields for flexible skill and work history storage
- Tracks chat history for conversational context

### Organizations Table
- Employer company information
- Contact details and industry classification

### Jobs Table
- Job listings with requirements and salary ranges
- Required skills stored as JSON array
- Status tracking (active/inactive)

### Applications Table
- Links workers to jobs they've applied for
- Stores AI-generated match scores and reasoning
- Application status tracking

## AI Integration

### Gemini API Usage
1. **Conversational Resume Building** (gemini-2.5-flash)
   - Multi-turn conversations with context retention
   - Multilingual support (English/Hindi)
   - Structured data extraction from natural language

2. **Skill Extraction** (gemini-2.5-flash)
   - Normalizes and categorizes raw skills
   - Generates ATS-friendly skill descriptions

3. **Job Matching** (gemini-2.5-pro)
   - Scores candidates 1-10 for each job
   - Provides reasoning for match scores
   - Considers skills, experience, location, and growth potential

4. **Resume Generation** (gemini-2.5-pro)
   - Creates professional, one-page resumes
   - Uses action verbs and quantifiable achievements
   - Optimized for Applicant Tracking Systems

5. **Translation** (gemini-2.5-flash)
   - Real-time UI and response translation
   - Supports English and Hindi

## Environment Variables Required
- `GEMINI_API_KEY` - Google Gemini API key (required for AI features)
- `SESSION_SECRET` - Flask session secret (auto-configured)

## Security Features
- Indian phone number validation (10 digits, starts with 6-9)
- Input sanitization using Bleach
- HTTP-only session cookies
- 24-hour session expiration
- CSRF protection via session management

## Recent Changes (October 18, 2025)
- Initial project setup with complete implementation
- Integrated Gemini AI for all conversational and matching features
- Implemented worker journey (chat → resume → jobs)
- Implemented employer journey (dashboard → post job → view matches)
- Added responsive design for mobile compatibility
- Voice input support using Web Speech API
- PDF resume generation and download
- Multilingual support (English/Hindi)
- Implemented lazy-loading for Gemini client to gracefully handle missing API keys
- Application successfully tested and verified working

## User Preferences
- None specified yet

## Development Notes
- Database is SQLite for easy development; can be upgraded to PostgreSQL for production
- All AI features use the Gemini API via the Replit integration
- Voice input requires modern browsers (Chrome, Edge) with Web Speech API support
- PDF generation uses ReportLab for cross-platform compatibility
