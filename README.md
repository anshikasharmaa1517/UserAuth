# NextBigE Assignment - User Management API

A Django REST API project for user management with JWT authentication, custom user model, and IP tracking middleware.

## Features

- Custom User Model extending Django's AbstractUser
- Indian phone number validation
- JWT token authentication
- IP address tracking middleware
- Docker support with PostgreSQL
- Comprehensive test coverage with Pytest

## Tech Stack

- Django 4.2.7
- Django REST Framework 3.14.0
- Django REST Framework SimpleJWT 5.3.0
- PostgreSQL 15
- Docker & Docker Compose
- Pytest for testing

## Project Structure

```
.
├── core/                   # Django project settings
│   ├── settings.py        # Project settings
│   ├── urls.py            # Main URL configuration
│   └── ...
├── users/                  # Users app
│   ├── models.py          # Custom User model
│   ├── views.py           # API views
│   ├── serializers.py     # DRF serializers
│   ├── middleware.py      # IP capture middleware
│   ├── tests.py           # Pytest test cases
│   └── ...
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose setup
└── README.md
```

## Setup Instructions

### Using Docker (Recommended)

1. Clone the repository:

```bash
git clone <repository-url>
cd nextBigE-assignment
```

2. Create a `.env` file from the example:

```bash
cp .env.example .env
```

3. Build and run containers:

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`

### Local Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure environment variables in `.env`:

```bash
cp .env.example .env
# Edit .env with your settings
```

3. Run migrations:

```bash
python manage.py migrate
```

4. Create superuser:

```bash
python manage.py createsuperuser
```

5. Run development server:

```bash
python manage.py runserver
```

## API Endpoints

### 1. Register User

```
POST /api/register/
Content-Type: application/json

Request Body:
{
    "username": "john_doe",
    "email": "john@example.com",
    "phone_number": "+919876543210",
    "date_of_birth": "1990-01-01",
    "password": "SecurePass123!",
    "password2": "SecurePass123!"
}

Response:
{
    "user": {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "phone_number": "+919876543210",
        "date_of_birth": "1990-01-01",
        "last_login_ip": null,
        "last_login": null
    },
    "tokens": {
        "refresh": "...",
        "access": "..."
    }
}
```

### 2. Login User

```
POST /api/login/
Content-Type: application/json

Request Body:
{
    "username": "john_doe",
    "password": "SecurePass123!"
}

Response:
{
    "user": {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "phone_number": "+919876543210",
        "date_of_birth": "1990-01-01",
        "last_login_ip": "192.168.1.100",
        "last_login": "2024-01-15T10:30:00Z"
    },
    "tokens": {
        "refresh": "...",
        "access": "..."
    }
}
```

### 3. Get User Profile

```
GET /api/profile/
Authorization: Bearer <access_token>

Response:
{
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "phone_number": "+919876543210",
    "date_of_birth": "1990-01-01",
    "last_login_ip": "192.168.1.100",
    "last_login": "2024-01-15T10:30:00Z"
}
```

## Testing

Run tests with Pytest:

```bash
# With Docker
docker-compose run web pytest

# Locally
pytest

# With coverage
pytest --cov=users

# Verbose output
pytest -v
```

## Quick Start

```
# Local (SQLite)
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

# Docker (PostgreSQL)
docker-compose down -v && docker-compose up --build
```

## Docker Setup

- Builds the web image from `Dockerfile`
- Starts PostgreSQL 15 with database `nextbigdb`
- Runs migrations automatically and starts API on port 8000

Common commands:

```
docker-compose up --build              # build + start
docker-compose logs -f                 # tail logs
docker-compose exec web pytest         # run tests in container
docker-compose exec web python manage.py createsuperuser
docker-compose down -v                 # stop and clear volumes
```

## Database Troubleshooting

- Error: `FATAL:  database "nextbiguser" does not exist`

  - Cause: health check or stale volume referencing wrong DB name
  - Fix: `docker-compose down -v && docker-compose up --build`
  - Note: Health check targets `nextbigdb` now

- Switch between SQLite (local) and Postgres (Docker):
  - Local uses SQLite automatically when `DB_HOST` is empty
  - Docker sets `DB_HOST=db` and uses Postgres

## Custom User Model

The project uses a custom User model with additional fields:

- `phone_number`: Validated for Indian phone numbers (format: +91XXXXXXXXXX)
- `date_of_birth`: User's date of birth
- `last_login_ip`: IP address from the last login

## Middleware

The `IPCaptureMiddleware` captures the user's IP address from request headers:

- Checks `HTTP_X_FORWARDED_FOR` for forwarded IPs
- Falls back to `REMOTE_ADDR` for direct connections
- Stores IP in `last_login_ip` field on login

## JWT Authentication

The API uses JWT tokens for authentication:

- **Access Token**: 1 hour lifetime
- **Refresh Token**: 7 days lifetime
- **Token Header**: `Authorization: Bearer <token>`

## Indian Phone Number Format

Phone numbers must follow Indian format:

- Starts with +91
- Followed by 10 digits
- Example: `+919876543210`

## Admin Interface

Access Django admin at `http://localhost:8000/admin/`

## License

This project is part of the NextBigE assignment.
