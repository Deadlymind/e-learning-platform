# NovaLearn Backend

Django REST Framework backend for the NovaLearn e-learning platform.

## Tech Stack

- **Django 5.0.1** - Web framework
- **Django REST Framework** - API framework
- **PostgreSQL** - Database
- **Simple JWT** - Authentication
- **Django CORS Headers** - CORS handling

## Project Structure

```
backend/
├── novalearn_backend/    # Main project settings
├── users/                # User management & authentication
├── courses/              # Courses, modules, lessons
├── learning/             # Enrollments & progress tracking
├── assessments/          # Quizzes & assessments
└── core/                 # Shared utilities & permissions
```

## Setup Instructions

### Prerequisites

- Python 3.10 or higher
- PostgreSQL 12 or higher
- pip or poetry

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Database Setup

Create a PostgreSQL database:

```bash
psql -U postgres
CREATE DATABASE novalearn_db;
CREATE USER novalearn_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE novalearn_db TO novalearn_user;
\q
```

### 4. Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and update the following:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=novalearn_db
DB_USER=novalearn_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - Login (get JWT tokens)
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/me/` - Get current user profile
- `PUT/PATCH /api/auth/me/` - Update profile

### Courses (Public)
- `GET /api/categories/` - List categories
- `GET /api/courses/` - List published courses
- `GET /api/courses/{slug}/` - Course detail
- `GET /api/courses/{slug}/modules/` - Course modules and lessons
- `GET /api/lessons/{id}/` - Lesson detail

### Enrollments
- `GET /api/enrollments/` - List user enrollments
- `POST /api/enrollments/` - Enroll in course
- `GET /api/progress/course/{id}/` - Course progress
- `POST /api/progress/lesson/complete/` - Mark lesson complete

### Quizzes
- `GET /api/quizzes/` - List quizzes
- `GET /api/quizzes/{id}/` - Quiz detail
- `POST /api/quizzes/submit/` - Submit quiz
- `GET /api/quiz-attempts/` - List attempts
- `GET /api/quiz-attempts/{id}/` - Attempt detail

### Instructor
- `GET /api/instructor/courses/` - List instructor's courses
- `POST /api/instructor/courses/` - Create course
- `PUT/PATCH /api/instructor/courses/{id}/` - Update course
- `DELETE /api/instructor/courses/{id}/` - Delete course
- CRUD endpoints for modules, lessons, quizzes

### Admin
- `GET /api/admin/dashboard/summary/` - Dashboard stats
- `GET /api/admin/users/` - List users
- `GET /api/admin/courses/` - List all courses
- `PATCH /api/admin/courses/{id}/toggle_published/` - Publish/unpublish course

## User Roles

- **STUDENT** - Default role, can enroll and learn
- **INSTRUCTOR** - Can create and manage courses
- **ADMIN** - Can manage users and moderate content

## Development

### Create Migrations

```bash
python manage.py makemigrations
```

### Run Tests

```bash
python manage.py test
```

### Access Admin Panel

Visit `http://localhost:8000/admin/` and log in with your superuser credentials.

## Production Deployment

1. Set `DEBUG=False` in production
2. Update `ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS`
3. Use a strong `SECRET_KEY`
4. Configure proper database credentials
5. Set up static file serving
6. Use gunicorn or uwsgi as WSGI server

```bash
pip install gunicorn
gunicorn novalearn_backend.wsgi:application
```
