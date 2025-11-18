# NovaLearn - E-Learning Platform

A complete, production-ready e-learning platform built with Django REST Framework and Next.js.

## Overview

NovaLearn is a comprehensive online learning platform that enables organizations to deliver courses to students, manage instructors, and track learning progress. The platform supports multiple roles (Students, Instructors, Admins) with role-based access control.

## Features

### For Students
- Browse and search courses by category, level, and keywords
- Enroll in courses
- Track learning progress
- Complete lessons and mark them as done
- Take quizzes and view results
- View personalized dashboard

### For Instructors
- Create and manage courses
- Organize content into modules and lessons
- Create quizzes with multiple choice questions
- Publish/unpublish courses
- Track student enrollments

### For Admins
- Manage users and roles
- Approve/moderate courses
- View platform statistics
- Monitor activity across the platform

## Tech Stack

### Backend
- **Django 5.0.1** - Web framework
- **Django REST Framework** - RESTful API
- **PostgreSQL** - Database
- **Simple JWT** - Authentication
- **Django CORS Headers** - CORS handling

### Frontend
- **Next.js 15** - React framework with App Router
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI component library
- **Lucide React** - Icons

## Project Structure

```
e-learning-platform/
├── backend/                 # Django REST API
│   ├── novalearn_backend/  # Main project settings
│   ├── users/              # User management & auth
│   ├── courses/            # Courses, modules, lessons
│   ├── learning/           # Enrollments & progress
│   ├── assessments/        # Quizzes & assessments
│   ├── core/               # Shared utilities
│   ├── requirements.txt    # Python dependencies
│   └── README.md
│
└── frontend/               # Next.js app
    ├── app/                # App Router pages
    ├── components/         # React components
    ├── contexts/           # React contexts
    ├── lib/                # Utilities & API client
    ├── types/              # TypeScript types
    ├── package.json        # Node dependencies
    └── README.md
```

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 12+
- npm or pnpm

### 1. Clone the Repository

```bash
git clone <repository-url>
cd e-learning-platform
```

### 2. Set Up Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your database credentials

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

Backend will run at `http://localhost:8000`

### 3. Set Up Frontend

```bash
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local
# Edit .env.local if needed (default: http://localhost:8000/api)

# Start development server
npm run dev
```

Frontend will run at `http://localhost:3000`

## Environment Variables

### Backend (.env)
```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=novalearn_db
DB_USER=novalearn_user
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

JWT_ACCESS_TOKEN_LIFETIME_MINUTES=60
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

## API Documentation

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - Login and get JWT tokens
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/me/` - Get current user profile

### Courses
- `GET /api/categories/` - List all categories
- `GET /api/courses/` - List published courses (supports filtering)
- `GET /api/courses/{slug}/` - Get course details
- `GET /api/courses/{slug}/modules/` - Get course modules and lessons

### Enrollments & Progress
- `GET /api/enrollments/` - List user's enrollments
- `POST /api/enrollments/` - Enroll in a course
- `POST /api/progress/lesson/complete/` - Mark lesson complete
- `GET /api/progress/course/{id}/` - Get course progress

### Quizzes
- `GET /api/quizzes/` - List quizzes
- `GET /api/quizzes/{id}/` - Get quiz details
- `POST /api/quizzes/submit/` - Submit quiz answers
- `GET /api/quiz-attempts/` - List quiz attempts

### Instructor (Requires INSTRUCTOR role)
- `GET /api/instructor/courses/` - List instructor's courses
- `POST /api/instructor/courses/` - Create new course
- CRUD endpoints for modules, lessons, and quizzes

### Admin (Requires ADMIN role)
- `GET /api/admin/dashboard/summary/` - Platform statistics
- `GET /api/admin/users/` - List all users
- `GET /api/admin/courses/` - List all courses
- `PATCH /api/admin/courses/{id}/toggle_published/` - Publish/unpublish course

## User Roles

- **STUDENT** (default) - Can browse courses, enroll, learn, and take quizzes
- **INSTRUCTOR** - Can create and manage their own courses
- **ADMIN** - Can manage users and moderate all content

## Development

### Backend Testing
```bash
cd backend
python manage.py test
```

### Frontend Development
```bash
cd frontend
npm run dev      # Development server
npm run build    # Production build
npm run lint     # Run linter
```

## Database Models

### Users App
- User (custom user model with roles)

### Courses App
- Category
- Course
- Module
- Lesson

### Learning App
- Enrollment
- LessonProgress
- CourseProgress

### Assessments App
- Quiz
- Question
- Option
- QuizAttempt
- QuizAnswer

## Deployment

### Backend Deployment
1. Set `DEBUG=False` in production
2. Configure proper `ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS`
3. Use a strong `SECRET_KEY`
4. Set up PostgreSQL database
5. Collect static files: `python manage.py collectstatic`
6. Use gunicorn or uwsgi as WSGI server

### Frontend Deployment
1. Build the application: `npm run build`
2. Set `NEXT_PUBLIC_API_URL` to production API
3. Deploy to Vercel, Netlify, or any Node.js host

## Future Enhancements

### MVP Features (To Implement)
- Lesson viewing page with video player
- Quiz-taking interface with results
- Instructor course creation UI
- Admin dashboard UI
- Real-time progress updates

### Future Additions
- Payment integration (Stripe)
- Certificates upon completion
- Discussion forums
- Live classes (WebRTC)
- Mobile app (React Native)
- Course reviews and ratings
- Advanced analytics

## Contributing

This is a starter template for an e-learning platform. Feel free to:
- Add new features
- Improve existing functionality
- Fix bugs
- Enhance documentation

## License

This project is open source and available under the MIT License.

## Support

For questions or issues:
- Backend: See `backend/README.md`
- Frontend: See `frontend/README.md`
- Create an issue in the repository

## Acknowledgments

Built with:
- Django & Django REST Framework
- Next.js & React
- Tailwind CSS
- shadcn/ui
- PostgreSQL

---

**NovaLearn** - Empowering learners worldwide with quality online education.
