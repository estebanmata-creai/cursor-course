# 🐳 Docker Setup for E-commerce Frontend

This document explains how to use the multi-stage Dockerfile for the E-commerce Frontend with React, Vite, TypeScript, and Nginx.

## 📋 Features

- **Multi-stage build** with separate stages for development, production, and testing
- **Node.js 18 Alpine** for optimal performance and security
- **pnpm** for fast package management
- **Nginx Alpine** for production serving
- **Asset optimization** with compression and caching
- **Security headers** and hardening
- **Non-root user** for enhanced security
- **Health checks** for container monitoring

## 🏗️ Build Stages

### 1. **Base Stage** (`base`)
- Node.js 18 Alpine base image
- pnpm package manager installation
- Common dependencies setup

### 2. **Dependencies Stage** (`dependencies`)
- Package.json and lock file copying
- Dependency installation with pnpm
- Optimized layer caching

### 3. **Development Stage** (`development`)
- Full development environment
- Hot reload enabled
- Volume mounting for live code changes
- Non-root user for security

### 4. **Build Stage** (`builder`)
- Production build with Vite
- TypeScript compilation
- Asset optimization
- Environment variables configuration

### 5. **Production Dependencies Stage** (`production-deps`)
- Production-only dependencies
- Optimized for minimal size

### 6. **Production Stage** (`production`)
- Nginx Alpine for serving
- Security headers and hardening
- Asset compression and caching
- Non-root user for security

### 7. **Testing Stage** (`testing`)
- Complete testing environment
- All dependencies including test frameworks
- Test execution environment

## 🚀 Quick Start

### Development Environment

```bash
# Build and run development container
docker-compose up frontend-dev

# Or build manually
docker build --target development -t ecommerce-frontend-dev .
docker run -p 3000:3000 -v $(pwd):/app -v /app/node_modules ecommerce-frontend-dev
```

### Production Environment

```bash
# Build and run production container
docker-compose up frontend-prod

# Or build manually
docker build --target production -t ecommerce-frontend-prod .
docker run -p 80:80 ecommerce-frontend-prod
```

### Testing Environment

```bash
# Run tests
docker-compose up frontend-test

# Or build manually
docker build --target testing -t ecommerce-frontend-test .
docker run ecommerce-frontend-test
```

## 🔧 Docker Commands

### Build Commands

```bash
# Build specific stage
docker build --target development -t ecommerce-frontend-dev .
docker build --target production -t ecommerce-frontend-prod .
docker build --target testing -t ecommerce-frontend-test .

# Build with build arguments
docker build \
  --build-arg BUILD_DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ') \
  --build-arg VERSION=1.0.0 \
  --build-arg VCS_REF=$(git rev-parse --short HEAD) \
  --target production \
  -t ecommerce-frontend-prod .
```

### Run Commands

```bash
# Development with volume mounting
docker run -p 3000:3000 -v $(pwd):/app -v /app/node_modules ecommerce-frontend-dev

# Production
docker run -p 80:80 ecommerce-frontend-prod

# Testing
docker run ecommerce-frontend-test

# With environment variables
docker run -p 80:80 \
  -e NODE_ENV=production \
  -e VITE_API_URL=http://localhost:8000 \
  ecommerce-frontend-prod
```

### Health Check

```bash
# Check container health
docker inspect --format='{{.State.Health.Status}}' <container_name>

# Manual health check
curl -f http://localhost/health
```

## 🐳 Docker Compose Usage

### Development

```bash
# Start development environment
docker-compose up frontend-dev

# Start with backend
docker-compose up frontend-dev backend

# Run in background
docker-compose up -d frontend-dev
```

### Production

```bash
# Start production environment
docker-compose up frontend-prod

# Start with resource limits
docker-compose up frontend-prod backend
```

### Testing

```bash
# Run tests
docker-compose up frontend-test

# Run tests with coverage
docker-compose run frontend-test pnpm test
```

## 🔒 Security Features

### Security Headers
- **X-Frame-Options**: Prevents clickjacking
- **X-Content-Type-Options**: Prevents MIME sniffing
- **X-XSS-Protection**: XSS protection
- **Referrer-Policy**: Controls referrer information
- **Permissions-Policy**: Controls browser features
- **Content-Security-Policy**: Prevents XSS attacks
- **Strict-Transport-Security**: Enforces HTTPS

### Non-root User
- Container runs as `nginx` user (UID 1001) instead of root
- Enhanced security for production deployments

### Asset Security
- Static assets served with security headers
- Hidden files and backup files denied
- Proper MIME type handling

## 📊 Performance Optimizations

### Asset Optimization
- **Gzip compression** for text-based assets
- **Asset caching** with long-term expiration
- **Immutable assets** for better caching
- **Vary headers** for proper compression

### Nginx Optimizations
- **Worker processes** auto-scaling
- **Epoll** for efficient event handling
- **Multi-accept** for better concurrency
- **Keep-alive** connections
- **Rate limiting** for API endpoints

### Build Optimizations
- **Layer caching** for faster builds
- **Multi-stage builds** for minimal production images
- **Alpine Linux** for smaller base images
- **pnpm** for faster dependency installation

## 🛠️ Development Workflow

### 1. Local Development
```bash
# Start development container
docker-compose up frontend-dev

# Make code changes (auto-reload enabled)
# Access app at http://localhost:3000
# API proxy to backend at http://localhost:8000
```

### 2. Testing
```bash
# Run tests
docker-compose up frontend-test

# Run specific test
docker-compose run frontend-test pnpm test -- --grep "specific test"
```

### 3. Production Deployment
```bash
# Build production image
docker build --target production -t ecommerce-frontend-prod .

# Deploy with docker-compose
docker-compose up frontend-prod
```

## 🔍 Monitoring and Debugging

### Container Logs
```bash
# View logs
docker-compose logs frontend-dev
docker-compose logs frontend-prod

# Follow logs
docker-compose logs -f frontend-dev
```

### Container Inspection
```bash
# Inspect container
docker inspect ecommerce-frontend-dev

# Check health status
docker inspect --format='{{.State.Health.Status}}' ecommerce-frontend-dev

# Execute commands in running container
docker exec -it ecommerce-frontend-dev sh
```

### Resource Usage
```bash
# Monitor resource usage
docker stats ecommerce-frontend-dev

# Check container processes
docker exec ecommerce-frontend-dev ps aux
```

## 🚨 Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Change port mapping
   docker run -p 3001:3000 ecommerce-frontend-dev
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
   docker exec ecommerce-frontend-dev wget --spider http://localhost:3000
   ```

4. **Build failures**
   ```bash
   # Clean build
   docker build --no-cache --target development -t ecommerce-frontend-dev .
   ```

5. **Nginx configuration issues**
   ```bash
   # Test nginx configuration
   docker exec ecommerce-frontend-prod nginx -t
   ```

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `NODE_ENV` | Node environment | `development` |
| `VITE_API_URL` | Backend API URL | `http://localhost:8000` |

## 🔗 Useful Links

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [Vite Documentation](https://vitejs.dev/)
- [React Documentation](https://reactjs.org/)
- [TypeScript Documentation](https://www.typescriptlang.org/)

## 📞 Support

For issues related to Docker setup, please check:
1. Container logs: `docker-compose logs <service>`
2. Health status: `docker inspect <container>`
3. Resource usage: `docker stats <container>`
4. Nginx configuration: `docker exec <container> nginx -t`
