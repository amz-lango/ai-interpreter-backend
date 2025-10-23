# AI Interpreter Backend

A FastAPI-based backend for the AI Code Interpreter application with JWT authentication and database support.

## Features

- JWT token authentication
- Password hashing and verification
- User registration and login
- SQLAlchemy async database support
- Alembic database migrations
- CORS support for frontend integration

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables (optional):
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Run database migrations:
```bash
alembic upgrade head
```

4. Start the development server:
```bash
python -m app.main
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login with email and password
- `GET /api/v1/auth/me` - Get current user info (requires authentication)

### Health Check
- `GET /health` - Health check endpoint

## Database

The application uses SQLite by default with async SQLAlchemy. The database file will be created automatically as `ai_interpreter.db`.

### Models
- `User` - User accounts with authentication
- `CodeSession` - Code execution sessions

## Configuration

Key configuration options in `app/core/config.py`:
- `database_url` - Database connection string
- `auth_secret_key` - JWT signing key (change in production!)
- `auth_token_expire_minutes` - Token expiration time
- `cors_origins` - Allowed CORS origins

## Development

### Database Migrations
```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migrations
alembic downgrade -1
```

### Testing
```bash
pytest
```
