"""Quick Start Guide

## 5-Minute Setup

### 1. Prerequisites
- Python 3.11+ installed
- Docker installed (optional, for containerized setup)

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
cp .env .env.local
# Or keep the default .env file
```

### 4. Start Services
```bash
# Option 1: Docker Compose (recommended)
docker-compose up -d

# Option 2: Manual setup
# Start PostgreSQL, Redis, and MinIO separately
```

### 5. Run Application
```bash
python main.py
```

The API is now running at: http://localhost:8000

### 6. Access API Documentation
Open in browser: http://localhost:8000/docs

## Quick Examples

### Register User
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \\
  -H "Content-Type: application/json" \\
  -d '{
    "email": "user@example.com",
    "full_name": "John Doe",
    "password": "password123"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \\
  -H "Content-Type: application/json" \\
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

### Create Subject
```bash
curl -X POST http://localhost:8000/api/v1/subjects \\
  -H "Authorization: Bearer <token>" \\
  -H "Content-Type: application/json" \\
  -d '{
    "name": "Mathematics",
    "code": "MATH101",
    "description": "Basic Mathematics"
  }'
```

## Useful Commands

```bash
# View API docs
http://localhost:8000/docs

# Check health
curl http://localhost:8000/health

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

## Default Credentials

MinIO Console:
- URL: http://localhost:9001
- Username: minioadmin
- Password: minioadmin

## Troubleshooting

**Port already in use?**
```bash
lsof -i :8000  # Find process
kill -9 <PID>  # Kill process
```

**Permission denied on Linux?**
```bash
chmod +x docker/entrypoint.sh
```

**Database connection refused?**
```bash
# Ensure PostgreSQL is running
docker-compose logs postgres
docker-compose restart postgres
```

## Next Steps

1. Read the [README.md](README.md) for detailed documentation
2. Check the API docs at http://localhost:8000/docs
3. Explore the [modules](app/modules/) for available features
4. Run tests with `pytest`

## Support

For more help, see README.md or open an issue on GitHub.
"""
