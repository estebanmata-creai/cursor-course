#!/bin/bash

# =============================================================================
# Docker Build Script for E-commerce Frontend
# =============================================================================
# This script provides easy commands to build and run different stages
# of the multi-stage Dockerfile for the frontend
# =============================================================================

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
IMAGE_NAME="ecommerce-frontend"
VERSION="1.0.0"
BUILD_DATE=$(date -u +'%Y-%m-%dT%H:%M:%SZ')
VCS_REF=$(git rev-parse --short HEAD 2>/dev/null || echo "unknown")

# Functions
print_header() {
    echo -e "${BLUE}=============================================================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}=============================================================================${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Build function
build_stage() {
    local stage=$1
    local tag=$2
    local target=$3
    
    print_header "Building $stage stage"
    
    docker build \
        --build-arg BUILD_DATE="$BUILD_DATE" \
        --build-arg VERSION="$VERSION" \
        --build-arg VCS_REF="$VCS_REF" \
        --target "$target" \
        -t "$tag" \
        .
    
    print_success "Built $stage stage as $tag"
}

# Run function
run_container() {
    local image=$1
    local name=$2
    local port=$3
    local extra_args=$4
    
    print_header "Running $name container"
    
    docker run -d \
        --name "$name" \
        -p "$port:80" \
        $extra_args \
        "$image"
    
    print_success "Started $name container on port $port"
}

# Run development function
run_dev_container() {
    local image=$1
    local name=$2
    local port=$3
    local extra_args=$4
    
    print_header "Running $name container"
    
    docker run -d \
        --name "$name" \
        -p "$port:3000" \
        $extra_args \
        "$image"
    
    print_success "Started $name container on port $port"
}

# Clean function
clean_containers() {
    print_header "Cleaning up containers and images"
    
    # Stop and remove containers
    docker stop $(docker ps -q --filter "ancestor=$IMAGE_NAME") 2>/dev/null || true
    docker rm $(docker ps -aq --filter "ancestor=$IMAGE_NAME") 2>/dev/null || true
    
    # Remove images
    docker rmi $(docker images -q "$IMAGE_NAME*") 2>/dev/null || true
    
    print_success "Cleanup completed"
}

# Show usage
show_usage() {
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  dev         Build and run development environment"
    echo "  prod        Build and run production environment"
    echo "  test        Build and run testing environment"
    echo "  build-dev   Build development image only"
    echo "  build-prod  Build production image only"
    echo "  build-test  Build testing image only"
    echo "  run-dev     Run development container"
    echo "  run-prod    Run production container"
    echo "  run-test    Run testing container"
    echo "  stop        Stop all containers"
    echo "  clean       Clean up containers and images"
    echo "  logs        Show logs for running containers"
    echo "  health      Check health of running containers"
    echo "  help        Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 dev              # Build and run development"
    echo "  $0 build-prod        # Build production image"
    echo "  $0 run-dev           # Run development container"
    echo "  $0 clean             # Clean up everything"
}

# Main script logic
case "${1:-help}" in
    "dev")
        build_stage "development" "${IMAGE_NAME}-dev" "development"
        run_dev_container "${IMAGE_NAME}-dev" "ecommerce-frontend-dev" "3000" "-v $(pwd):/app -v /app/node_modules"
        print_success "Development environment ready at http://localhost:3000"
        ;;
    "prod")
        build_stage "production" "${IMAGE_NAME}-prod" "production"
        run_container "${IMAGE_NAME}-prod" "ecommerce-frontend-prod" "80"
        print_success "Production environment ready at http://localhost"
        ;;
    "test")
        build_stage "testing" "${IMAGE_NAME}-test" "testing"
        run_dev_container "${IMAGE_NAME}-test" "ecommerce-frontend-test" "3001" "-v $(pwd):/app -v /app/node_modules"
        print_success "Testing environment ready"
        ;;
    "build-dev")
        build_stage "development" "${IMAGE_NAME}-dev" "development"
        ;;
    "build-prod")
        build_stage "production" "${IMAGE_NAME}-prod" "production"
        ;;
    "build-test")
        build_stage "testing" "${IMAGE_NAME}-test" "testing"
        ;;
    "run-dev")
        run_dev_container "${IMAGE_NAME}-dev" "ecommerce-frontend-dev" "3000" "-v $(pwd):/app -v /app/node_modules"
        print_success "Development container started at http://localhost:3000"
        ;;
    "run-prod")
        run_container "${IMAGE_NAME}-prod" "ecommerce-frontend-prod" "80"
        print_success "Production container started at http://localhost"
        ;;
    "run-test")
        run_dev_container "${IMAGE_NAME}-test" "ecommerce-frontend-test" "3001" "-v $(pwd):/app -v /app/node_modules"
        print_success "Testing container started"
        ;;
    "stop")
        print_header "Stopping all containers"
        docker stop $(docker ps -q --filter "ancestor=$IMAGE_NAME") 2>/dev/null || true
        print_success "All containers stopped"
        ;;
    "clean")
        clean_containers
        ;;
    "logs")
        print_header "Container logs"
        docker logs $(docker ps -q --filter "ancestor=$IMAGE_NAME") 2>/dev/null || print_warning "No containers running"
        ;;
    "health")
        print_header "Container health status"
        for container in $(docker ps -q --filter "ancestor=$IMAGE_NAME"); do
            name=$(docker inspect --format='{{.Name}}' $container)
            health=$(docker inspect --format='{{.State.Health.Status}}' $container)
            echo -e "${BLUE}$name:${NC} $health"
        done
        ;;
    "help"|*)
        show_usage
        ;;
esac
