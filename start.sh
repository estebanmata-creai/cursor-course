#!/bin/bash

# =============================================================================
# E-commerce Application Startup Script
# =============================================================================
# This script provides easy commands to manage the complete e-commerce application
# =============================================================================

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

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

# Check if .env file exists
check_env() {
    if [ ! -f .env ]; then
        print_warning ".env file not found. Creating from template..."
        cp env.example .env
        print_success ".env file created. Please edit it with your configuration."
    fi
}

# Print application URLs
print_urls() {
    print_header "🌐 Application URLs"
    echo -e "${GREEN}Backend API:${NC} http://localhost:8000"
    echo -e "${GREEN}API Documentation:${NC} http://localhost:8000/docs"
    echo -e "${GREEN}Health Check:${NC} http://localhost:8000/health"
    echo -e "${GREEN}Products API:${NC} http://localhost:8000/products/"
    echo ""
    echo -e "${BLUE}Frontend:${NC} http://localhost:3000"
    echo -e "${BLUE}Full App (via Nginx):${NC} http://localhost"
    echo ""
    echo -e "${YELLOW}Database:${NC} localhost:5432"
    echo -e "${YELLOW}Redis Cache:${NC} localhost:6379"
    echo ""
    echo -e "${GREEN}🚀 Your e-commerce application is ready!${NC}"
}

# Wait for services to be healthy
wait_for_services() {
    print_header "⏳ Waiting for services to be ready..."
    
    local max_attempts=30
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        local all_healthy=true
        
        # Check backend health
        if docker-compose ps | grep -q "ecommerce-backend.*healthy"; then
            echo -e "${GREEN}✅ Backend is healthy${NC}"
        else
            echo -e "${YELLOW}⏳ Backend starting... (attempt $attempt/$max_attempts)${NC}"
            all_healthy=false
        fi
        
        # Check postgres health
        if docker-compose ps | grep -q "ecommerce-postgres.*healthy"; then
            echo -e "${GREEN}✅ Database is healthy${NC}"
        else
            echo -e "${YELLOW}⏳ Database starting... (attempt $attempt/$max_attempts)${NC}"
            all_healthy=false
        fi
        
        # Check redis health
        if docker-compose ps | grep -q "ecommerce-redis.*healthy"; then
            echo -e "${GREEN}✅ Redis is healthy${NC}"
        else
            echo -e "${YELLOW}⏳ Redis starting... (attempt $attempt/$max_attempts)${NC}"
            all_healthy=false
        fi
        
        # Check if all services are healthy
        if [ "$all_healthy" = true ]; then
            print_success "All services are healthy and ready!"
            return 0
        fi
        
        # Wait before next attempt
        sleep 5
        attempt=$((attempt + 1))
    done
    
    print_warning "Some services may not be fully ready yet, but continuing..."
    return 1
}

# Start services
start_services() {
    local profile=$1
    local services=$2
    
    print_header "Starting E-commerce Application"
    
    if [ -n "$profile" ]; then
        print_header "Starting with profile: $profile"
        docker-compose --profile $profile up -d $services
    else
        print_header "Starting all services"
        docker-compose up -d $services
    fi
    
    print_success "Services started successfully"
    
    # Wait for services to be healthy
    wait_for_services
    
    # Print URLs after services are ready
    print_urls
}

# Stop services
stop_services() {
    print_header "Stopping E-commerce Application"
    docker-compose down
    print_success "Services stopped successfully"
}

# Show status
show_status() {
    print_header "Service Status"
    docker-compose ps
    
    print_header "Health Status"
    for service in backend frontend postgres redis nginx; do
        if docker-compose ps | grep -q $service; then
            health=$(docker inspect --format='{{.State.Health.Status}}' ecommerce-$service 2>/dev/null || echo "unknown")
            echo -e "${BLUE}$service:${NC} $health"
        fi
    done
}

# Show logs
show_logs() {
    local service=$1
    
    if [ -n "$service" ]; then
        print_header "Logs for $service"
        docker-compose logs -f $service
    else
        print_header "All Service Logs"
        docker-compose logs -f
    fi
}

# Backup database
backup_database() {
    local backup_file="backup_$(date +%Y%m%d_%H%M%S).sql"
    
    print_header "Creating Database Backup"
    docker-compose exec postgres pg_dump -U ecommerce_user ecommerce > $backup_file
    print_success "Database backup created: $backup_file"
}

# Restore database
restore_database() {
    local backup_file=$1
    
    if [ -z "$backup_file" ]; then
        print_error "Please provide backup file: $0 restore <backup_file>"
        exit 1
    fi
    
    if [ ! -f "$backup_file" ]; then
        print_error "Backup file not found: $backup_file"
        exit 1
    fi
    
    print_header "Restoring Database from $backup_file"
    docker-compose exec -T postgres psql -U ecommerce_user ecommerce < $backup_file
    print_success "Database restored successfully"
}

# Clear cache
clear_cache() {
    print_header "Clearing Application Cache"
    
    # Clear Redis cache
    docker-compose exec redis redis-cli FLUSHALL
    print_success "Redis cache cleared"
    
    # Clear nginx cache
    docker-compose exec nginx rm -rf /var/cache/nginx/*
    print_success "Nginx cache cleared"
}

# Update services
update_services() {
    print_header "Updating Services"
    docker-compose pull
    docker-compose up -d --build
    print_success "Services updated successfully"
}

# Clean everything for fresh start
clean_start() {
    print_header "🧹 Cleaning Everything for Fresh Start"
    
    # Stop all services
    print_warning "Stopping all services..."
    docker-compose down --volumes --remove-orphans 2>/dev/null || true
    
    # Remove build cache
    print_warning "Removing build cache..."
    docker builder prune --all --force 2>/dev/null || true
    
    # Remove all images (optional - uncomment if you want to remove all images)
    # print_warning "Removing all images..."
    # docker image prune -a --force 2>/dev/null || true
    
    # Remove all volumes
    print_warning "Removing all volumes..."
    docker volume prune --force 2>/dev/null || true
    
    # Remove orphaned networks
    print_warning "Removing orphaned networks..."
    docker network prune --force 2>/dev/null || true
    
    # Force rebuild backend with no cache
    print_warning "Force rebuilding backend..."
    docker-compose build --no-cache backend
    
    print_success "Clean completed! Starting fresh..."
    
    # Start services fresh
    start_services "$2" "$3"
}

# Show usage
show_usage() {
    echo "Usage: $0 [COMMAND] [OPTIONS]"
    echo ""
    echo "Commands:"
    echo "  start [profile] [services]  Start services (dev, prod, test)"
    echo "  stop                        Stop all services"
    echo "  restart                     Restart all services"
    echo "  clean [profile] [services]  Clean everything and start fresh"
    echo "  status                      Show service status"
    echo "  logs [service]              Show logs (all or specific service)"
    echo "  urls                        Show application URLs"
    echo "  backup                      Backup database"
    echo "  restore <file>              Restore database from backup"
    echo "  cache                       Clear application cache"
    echo "  update                      Update and rebuild services"
    echo "  shell <service>             Open shell in service container"
    echo "  help                        Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 start                    # Start all services"
    echo "  $0 start dev                # Start development services"
    echo "  $0 start prod backend       # Start production backend only"
    echo "  $0 clean                    # Clean everything and start fresh"
    echo "  $0 clean dev                # Clean and start development services"
    echo "  $0 logs backend             # Show backend logs"
    echo "  $0 urls                     # Show application URLs"
    echo "  $0 shell postgres           # Open database shell"
    echo "  $0 backup                   # Backup database"
    echo "  $0 restore backup.sql       # Restore database"
}

# Main script logic
case "${1:-help}" in
    "start")
        check_env
        start_services "$2" "$3"
        ;;
    "stop")
        stop_services
        ;;
    "restart")
        stop_services
        sleep 5
        start_services "$2" "$3"
        ;;
    "clean")
        clean_start "$2" "$3"
        ;;
    "status")
        show_status
        ;;
    "logs")
        show_logs "$2"
        ;;
    "urls")
        print_urls
        ;;
    "backup")
        backup_database
        ;;
    "restore")
        restore_database "$2"
        ;;
    "cache")
        clear_cache
        ;;
    "update")
        update_services
        ;;
    "shell")
        if [ -z "$2" ]; then
            print_error "Please specify service: $0 shell <service>"
            exit 1
        fi
        docker-compose exec "$2" bash
        ;;
    "help"|*)
        show_usage
        ;;
esac
