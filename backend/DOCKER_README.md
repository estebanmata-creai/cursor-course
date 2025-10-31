# 🐳 Docker Setup for E-commerce Backend

This document explains how to use the multi-stage Dockerfile for the E-commerce Backend with Clean Architecture.

## 📋 Features

- **Multi-stage build** with separate stages for development, production, and testing
- **Python 3.11** slim base image for optimal performance
- **Non-root user** for enhanced security
- **Health checks** for container monitoring
- **Optimized layer caching** for faster builds
- **Security best practices** implementation

## 🏗️ Build Stages

### 1. **Base Stage** (`base`)
- Common dependencies and system setup
- Non-root user creation
- Environment variables configuration

### 2. **Development Stage** (`development`)
- All dependencies including development tools
- Hot reload enabled
- Volume mounting for live code changes

### 3. **Production Stage** (`production`)
- Optimized for production with minimal dependencies
- Multiple workers for better performance
- Security hardening

### 4. **Testing Stage** (`testing`)
- All dependencies including test frameworks
- Coverage reporting
- Test execution environment

## 🚀 Quick Start

### Development Environment

```bash
# Build and run development container
docker-compose up backend-dev

# Or build manually
docker build --target development -t ecommerce-backend-dev .
docker run -p 8000:8000 -v $(pwd):/app ecommerce-backend-dev
```

### Production Environment

```bash
# Build and run production container
docker-compose up backend-prod

# Or build manually
docker build --target production -t ecommerce-backend-prod .
docker run -p 8000:8000 ecommerce-backend-prod
```

### Testing Environment

```bash
# Run tests
docker-compose up backend-test

# Or build manually
docker build --target testing -t ecommerce-backend-test .
docker run ecommerce-backend-test
```

## 🔧 Docker Commands

### Build Commands

```bash
# Build specific stage
docker build --target development -t ecommerce-backend-dev .
docker build --target production -t ecommerce-backend-prod .
docker build --target testing -t ecommerce-backend-test .

# Build with build arguments
docker build \
  --build-arg BUILD_DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ') \
  --build-arg VERSION=1.0.0 \
  --build-arg VCS_REF=$(git rev-parse --short HEAD) \
  --target production \
  -t ecommerce-backend-prod .
```

### Run Commands

```bash
# Development with volume mounting
docker run -p 8000:8000 -v $(pwd):/app ecommerce-backend-dev

# Production
docker run -p 8000:8000 ecommerce-backend-prod

# Testing
docker run ecommerce-backend-test

# With environment variables
docker run -p 8000:8000 \
  -e ENVIRONMENT=production \
  -e DATABASE_URL=postgresql://user:pass@host:port/db \
  ecommerce-backend-prod
```

### Health Check

```bash
# Check container health
docker inspect --format='{{.State.Health.Status}}' <container_name>

# Manual health check
curl -f http://localhost:8000/health
```

## 🐳 Docker Compose Usage

### Development

```bash
# Start development environment
docker-compose up backend-dev

# Start with database
docker-compose up backend-dev database

# Run in background
docker-compose up -d backend-dev
```

### Production

```bash
# Start production environment
docker-compose up backend-prod

# Start with resource limits
docker-compose up backend-prod database
```

### Testing

```bash
# Run tests
docker-compose up backend-test

# Run tests with coverage
docker-compose run backend-test python -m pytest tests/ -v --cov=src
```

## 🔒 Security Features

### Non-root User
- Container runs as `appuser` (UID 1000) instead of root
- Enhanced security for production deployments

### Health Checks
- Built-in health monitoring
- Automatic container restart on health check failures
- Configurable intervals and timeouts

### Optimized Dependencies
- Production stage excludes development dependencies
- Minimal attack surface
- Reduced image size

## 📊 Performance Optimizations

### Layer Caching
- Dependencies installed before code copying
- Optimized layer ordering for better caching
- Reduced build times

### Production Optimizations
- Multiple workers for better concurrency
- Optimized Python settings
- Minimal system dependencies

## 🛠️ Development Workflow

### 1. Local Development
```bash
# Start development container
docker-compose up backend-dev

# Make code changes (auto-reload enabled)
# Access API at http://localhost:8000
# View docs at http://localhost:8000/docs
```

### 2. Testing
```bash
# Run tests
docker-compose up backend-test

# Run specific test
docker-compose run backend-test python -m pytest tests/unit/test_auth_services.py -v
```

### 3. Production Deployment
```bash
# Build production image
docker build --target production -t ecommerce-backend-prod .

# Deploy with docker-compose
docker-compose up backend-prod
```

## 🔍 Monitoring and Debugging

### Container Logs
```bash
# View logs
docker-compose logs backend-dev
docker-compose logs backend-prod

# Follow logs
docker-compose logs -f backend-dev
```

### Container Inspection
```bash
# Inspect container
docker inspect ecommerce-backend-dev

# Check health status
docker inspect --format='{{.State.Health.Status}}' ecommerce-backend-dev

# Execute commands in running container
docker exec -it ecommerce-backend-dev bash
```

### Resource Usage
```bash
# Monitor resource usage
docker stats ecommerce-backend-dev

# Check container processes
docker exec ecommerce-backend-dev ps aux
```

## 🚨 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Change port mapping
   docker run -p 8001:8000 ecommerce-backend-dev
   ```

2. **Permission issues**
   ```bash
   # Check file ownership
   ls -la
   # Fix ownership if needed
   sudo chown -R $USER:$USER .
   ```

3. **Health check failures**
   ```bash
   # Check if application is running
   docker exec ecommerce-backend-dev curl -f http://localhost:8000/health
   ```

4. **Build failures**
   ```bash
   # Clean build
   docker build --no-cache --target development -t ecommerce-backend-dev .
   ```

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PYTHONPATH` | Python path | `/app` |
| `ENVIRONMENT` | Environment type | `development` |
| `DATABASE_URL` | Database connection string | - |

## 🔗 Useful Links

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Uvicorn Documentation](https://www.uvicorn.org/)

## 📞 Support

For issues related to Docker setup, please check:
1. Container logs: `docker-compose logs <service>`
2. Health status: `docker inspect <container>`
3. Resource usage: `docker stats <container>`
