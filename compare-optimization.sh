#!/bin/bash

# =============================================================================
# Docker Optimization Comparison Script
# =============================================================================
# This script compares the original and optimized Docker setups
# to demonstrate the improvements achieved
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

# Build and compare images
compare_images() {
    local service=$1
    local original_dockerfile=$2
    local optimized_dockerfile=$3
    
    print_header "Comparing $service Images"
    
    # Build original image
    print_warning "Building original $service image..."
    time_start=$(date +%s)
    docker build -f $original_dockerfile -t ecommerce-$service-original . > /dev/null 2>&1
    time_end=$(date +%s)
    original_build_time=$((time_end - time_start))
    
    # Build optimized image
    print_warning "Building optimized $service image..."
    time_start=$(date +%s)
    docker build -f $optimized_dockerfile -t ecommerce-$service-optimized . > /dev/null 2>&1
    time_end=$(date +%s)
    optimized_build_time=$((time_end - time_start))
    
    # Get image sizes
    original_size=$(docker images ecommerce-$service-original --format "table {{.Size}}" | tail -n 1)
    optimized_size=$(docker images ecommerce-$service-optimized --format "table {{.Size}}" | tail -n 1)
    
    # Calculate improvement
    original_size_mb=$(echo $original_size | sed 's/[^0-9.]//g')
    optimized_size_mb=$(echo $optimized_size | sed 's/[^0-9.]//g')
    
    if [ -n "$original_size_mb" ] && [ -n "$optimized_size_mb" ]; then
        size_reduction=$(echo "scale=2; (($original_size_mb - $optimized_size_mb) / $original_size_mb) * 100" | bc)
        build_time_reduction=$(echo "scale=2; (($original_build_time - $optimized_build_time) / $original_build_time) * 100" | bc)
    else
        size_reduction="N/A"
        build_time_reduction="N/A"
    fi
    
    # Display results
    echo -e "${BLUE}Original $service:${NC}"
    echo "  Size: $original_size"
    echo "  Build Time: ${original_build_time}s"
    echo ""
    echo -e "${BLUE}Optimized $service:${NC}"
    echo "  Size: $optimized_size"
    echo "  Build Time: ${optimized_build_time}s"
    echo ""
    echo -e "${GREEN}Improvements:${NC}"
    echo "  Size Reduction: ${size_reduction}%"
    echo "  Build Time Reduction: ${build_time_reduction}%"
    echo ""
}

# Analyze Dockerfile layers
analyze_layers() {
    local service=$1
    local image=$2
    
    print_header "Analyzing $service Layers"
    
    echo "Layer Analysis:"
    docker history $image --format "table {{.CreatedBy}}\t{{.Size}}" | head -10
    echo ""
}

# Security analysis
analyze_security() {
    local service=$1
    local image=$2
    
    print_header "Security Analysis for $service"
    
    # Check for root user
    if docker run --rm $image whoami 2>/dev/null | grep -q "root"; then
        print_warning "$service runs as root user"
    else
        print_success "$service runs as non-root user"
    fi
    
    # Check for security tools
    if docker run --rm $image which curl 2>/dev/null >/dev/null; then
        print_success "$service has curl for health checks"
    else
        print_warning "$service missing curl for health checks"
    fi
    
    echo ""
}

# Performance analysis
analyze_performance() {
    local service=$1
    local image=$2
    
    print_header "Performance Analysis for $service"
    
    # Check startup time
    time_start=$(date +%s)
    container_id=$(docker run -d $image)
    time_end=$(date +%s)
    startup_time=$((time_end - time_start))
    
    print_success "Startup time: ${startup_time}s"
    
    # Clean up
    docker stop $container_id >/dev/null 2>&1
    docker rm $container_id >/dev/null 2>&1
    
    echo ""
}

# Main comparison function
run_comparison() {
    print_header "Docker Optimization Comparison"
    
    # Check if Docker is running
    if ! docker info >/dev/null 2>&1; then
        print_error "Docker is not running. Please start Docker and try again."
        exit 1
    fi
    
    # Compare backend
    if [ -f "backend/Dockerfile" ] && [ -f "backend/Dockerfile.optimized" ]; then
        compare_images "backend" "backend/Dockerfile" "backend/Dockerfile.optimized"
        analyze_layers "backend" "ecommerce-backend-optimized"
        analyze_security "backend" "ecommerce-backend-optimized"
        analyze_performance "backend" "ecommerce-backend-optimized"
    else
        print_warning "Backend Dockerfiles not found. Skipping backend comparison."
    fi
    
    # Compare frontend
    if [ -f "frontend/Dockerfile" ] && [ -f "frontend/Dockerfile.optimized" ]; then
        compare_images "frontend" "frontend/Dockerfile" "frontend/Dockerfile.optimized"
        analyze_layers "frontend" "ecommerce-frontend-optimized"
        analyze_security "frontend" "ecommerce-frontend-optimized"
        analyze_performance "frontend" "ecommerce-frontend-optimized"
    else
        print_warning "Frontend Dockerfiles not found. Skipping frontend comparison."
    fi
    
    # Compare docker-compose files
    if [ -f "docker-compose.yml" ] && [ -f "docker-compose.optimized.yml" ]; then
        print_header "Docker Compose Comparison"
        
        original_services=$(grep -c "container_name:" docker-compose.yml)
        optimized_services=$(grep -c "container_name:" docker-compose.optimized.yml)
        
        echo "Original docker-compose.yml: $original_services services"
        echo "Optimized docker-compose.yml: $optimized_services services"
        echo ""
        
        # Check for security options
        if grep -q "security_opt:" docker-compose.optimized.yml; then
            print_success "Optimized compose includes security options"
        else
            print_warning "Optimized compose missing security options"
        fi
        
        if grep -q "read_only: true" docker-compose.optimized.yml; then
            print_success "Optimized compose includes read-only filesystems"
        else
            print_warning "Optimized compose missing read-only filesystems"
        fi
        
        if grep -q "tmpfs:" docker-compose.optimized.yml; then
            print_success "Optimized compose includes tmpfs for temporary files"
        else
            print_warning "Optimized compose missing tmpfs configuration"
        fi
        
        echo ""
    else
        print_warning "Docker compose files not found. Skipping compose comparison."
    fi
    
    print_header "Summary"
    print_success "Optimization comparison completed!"
    print_warning "Note: This is a demonstration script. Actual results may vary based on your system and Docker configuration."
}

# Clean up function
cleanup() {
    print_header "Cleaning up test images"
    
    # Remove test images
    docker rmi ecommerce-backend-original ecommerce-backend-optimized 2>/dev/null || true
    docker rmi ecommerce-frontend-original ecommerce-frontend-optimized 2>/dev/null || true
    
    print_success "Cleanup completed"
}

# Show usage
show_usage() {
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  compare     Run full comparison analysis"
    echo "  cleanup     Clean up test images"
    echo "  help        Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 compare  # Run comparison analysis"
    echo "  $0 cleanup  # Clean up test images"
}

# Main script logic
case "${1:-compare}" in
    "compare")
        run_comparison
        ;;
    "cleanup")
        cleanup
        ;;
    "help"|*)
        show_usage
        ;;
esac
