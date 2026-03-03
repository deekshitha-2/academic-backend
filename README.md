"""README - Full Documentation"""
# Academic Platform Backend API

A comprehensive FastAPI backend for an academic platform with user authentication, exam management, document storage, gamification, and career readiness scoring.

## Features

- **Authentication**: JWT-based user authentication with registration and login
- **User Profiles**: User profile management with skills tracking
- **Course/Subject Management**: Create and manage courses/subjects
- **Exam System**: Full exam management with questions, attempts, and scoring
- **Document Storage**: Upload and manage files using MinIO S3-compatible storage
- **Dashboard**: User statistics and analytics
- **Gamification**: Points and rewards system
- **Career Readiness**: Job readiness scoring based on exam performance
- **Rate Limiting**: Request rate limiting using Redis
- **Event-Driven Architecture**: In-memory event bus for decoupled operations

## Technology Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Caching**: Redis
- **File Storage**: MinIO (S3-compatible)
- **Authentication**: JWT with bcrypt
- **API Documentation**: Swagger UI (auto-generated)
- **Testing**: Pytest
- **Migration**: Alembic

## Project Structure

```
backend/
├── app/
│   ├── core/              # Configuration and security
│   ├── infrastructure/    # Database, Redis, Storage
│   ├── middleware/        # Request processing
│   ├── modules/           # Feature modules
│   ├── events/            # Event-driven architecture
│   └── utils/             # Utility functions
├── tests/                 # Test suite
├── alembic/               # Database migrations
├── docker/                # Container setup
└── requirements.txt       # Dependencies
```

## Installation

### Prerequisites
- Python 3.11+
- Docker & Docker Compose (for containerized setup)
- PostgreSQL 16+
- Redis 7+
- MinIO

### Development Setup

1. Clone the repository
```bash
git clone <repo-url>
cd backend
```

2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Configure environment
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Start services (using Docker Compose)
```bash
docker-compose up -d
```

6. Run migrations
```bash
alembic upgrade head
```

7. Start development server
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, open your browser to:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Configuration

Configuration is managed through `.env` file and `app/core/config.py`:

- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection URL
- `SECRET_KEY`: JWT secret key (change in production!)
- `MINIO_ENDPOINT`: MinIO server endpoint
- `DEBUG`: Debug mode (set to False in production)

## Available Modules

### Auth (`/api/v1/auth`)
- POST `/register`: Register new user
- POST `/login`: Login user
- POST `/refresh`: Refresh access token

### Users (`/api/v1/users`)
- GET `/me`: Get current user profile
- PUT `/me`: Update user profile

### Subjects (`/api/v1/subjects`)
- POST ``: Create subject
- GET ``: List all subjects
- GET `/{id}`: Get subject details
- PUT `/{id}`: Update subject
- DELETE `/{id}`: Delete subject

### Exams (`/api/v1/exams`)
- POST ``: Create exam
- GET ``: List exams
- GET `/{id}`: Get exam details
- POST `/{id}/questions`: Add question
- GET `/{id}/questions`: Get exam questions
- POST `/{id}/start`: Start exam attempt
- POST `/attempts/{id}/submit`: Submit answer
- POST `/attempts/{id}/complete`: Complete exam

### Documents (`/api/v1/documents`)
- POST `/upload`: Upload document
- GET ``: List user documents
- DELETE `/{id}`: Delete document

### Dashboard (`/api/v1/dashboard`)
- GET `/me`: Get user dashboard with statistics

### Points (`/api/v1/points`)
- GET `/me`: Get user total points
- GET `/me/history`: Get points history

### Career (`/api/v1/career`)
- GET `/me`: Get career readiness score
- POST `/me/recalculate`: Recalculate score

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_api.py -v
```

## Docker Deployment

### Build and Run

```bash
# Build image
docker build -f docker/Dockerfile -t academic-api .

# Run container
docker run -p 8000:8000 --env-file .env academic-api
```

### Using Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## Database Migrations

### Create Migration
```bash
alembic revision --autogenerate -m "Description"
```

### Apply Migrations
```bash
alembic upgrade head
```

### Revert Migration
```bash
alembic downgrade -1
```

## Development Commands

```bash
# Install dependencies
make install

# Run development server
make dev

# Run tests
make test

# Format code
make format

# Start Docker services
make docker-up

# Stop Docker services
make docker-down
```

## Architecture Decisions

1. **Modular Structure**: Each feature is a self-contained module with models, schemas, repository, service, and routes
2. **Separation of Concerns**: Clear separation between data access (repository), business logic (service), and HTTP handling (routes)
3. **Dependency Injection**: FastAPI's dependency injection for database sessions and authentication
4. **Event-Driven**: EventBus for decoupled communication between modules
5. **Caching**: Redis for session caching and rate limiting
6. **File Storage**: MinIO for durable object storage with S3 compatibility

## Security Considerations

- JWT tokens with configurable expiration
- Password hashing with bcrypt
- CORS configuration
- Rate limiting middleware
- Environment-based configuration
- No hardcoded secrets

## Performance Optimization

- Database connection pooling
- Redis caching for frequently accessed data
- Query optimization with SQLAlchemy
- Async request handling with FastAPI
- Gzip compression support

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check DATABASE_URL in .env
- Verify database exists

### Redis Connection Error
- Ensure Redis is running: `redis-cli ping`
- Check REDIS_URL configuration

### MinIO Connection Error
- Ensure MinIO server is running
- Check MINIO_ENDPOINT and credentials

## Contributing

1. Create feature branch: `git checkout -b feature/name`
2. Make changes and test
3. Run linting and formatting
4. Submit pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.
"""
