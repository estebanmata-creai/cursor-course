#!/bin/bash

# =============================================================================
# GitHub Actions Workflow Setup Script
# =============================================================================
# This script helps set up the GitHub Actions environment for the E-commerce Backend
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

# Check if running in GitHub Actions
check_environment() {
    if [ -n "$GITHUB_ACTIONS" ]; then
        print_success "Running in GitHub Actions environment"
    else
        print_warning "Not running in GitHub Actions environment"
    fi
}

# Check required tools
check_tools() {
    print_header "Checking Required Tools"
    
    # Check Python
    if command -v python3 &> /dev/null; then
        python_version=$(python3 --version)
        print_success "Python: $python_version"
    else
        print_error "Python3 not found"
        exit 1
    fi
    
    # Check Docker
    if command -v docker &> /dev/null; then
        docker_version=$(docker --version)
        print_success "Docker: $docker_version"
    else
        print_error "Docker not found"
        exit 1
    fi
    
    # Check AWS CLI
    if command -v aws &> /dev/null; then
        aws_version=$(aws --version)
        print_success "AWS CLI: $aws_version"
    else
        print_warning "AWS CLI not found (optional for local testing)"
    fi
}

# Install Python dependencies
install_dependencies() {
    print_header "Installing Python Dependencies"
    
    cd backend
    
    # Install base dependencies
    python3 -m pip install --upgrade pip
    pip install -r requirements.txt
    
    # Install additional tools for CI/CD
    pip install bandit safety flake8 mypy
    
    print_success "Dependencies installed successfully"
    
    cd ..
}

# Run local tests
run_local_tests() {
    print_header "Running Local Tests"
    
    cd backend
    
    # Run unit tests
    print_warning "Running unit tests..."
    pytest tests/unit/ -v --cov=src --cov-report=term-missing
    
    # Run integration tests
    print_warning "Running integration tests..."
    pytest tests/integration/ -v --cov=src --cov-append
    
    # Run E2E tests
    print_warning "Running E2E tests..."
    pytest tests/e2e/ -v --cov=src --cov-append
    
    print_success "All tests completed successfully"
    
    cd ..
}

# Run security scans
run_security_scans() {
    print_header "Running Security Scans"
    
    cd backend
    
    # Run Bandit
    print_warning "Running Bandit security scan..."
    bandit -r src/ -f json -o bandit-report.json
    bandit -r src/ -f txt
    
    # Run Safety
    print_warning "Running Safety dependency scan..."
    safety check --json --output safety-report.json
    safety check
    
    print_success "Security scans completed successfully"
    
    cd ..
}

# Test Docker build
test_docker_build() {
    print_header "Testing Docker Build"
    
    cd backend
    
    # Build development image
    print_warning "Building development image..."
    docker build -f Dockerfile.optimized --target development -t ecommerce-backend-dev .
    
    # Build production image
    print_warning "Building production image..."
    docker build -f Dockerfile.optimized --target production -t ecommerce-backend-prod .
    
    # Test images
    print_warning "Testing development image..."
    docker run --rm ecommerce-backend-dev python --version
    
    print_warning "Testing production image..."
    docker run --rm ecommerce-backend-prod python --version
    
    print_success "Docker builds completed successfully"
    
    cd ..
}

# Check GitHub Actions workflow files
check_workflows() {
    print_header "Checking GitHub Actions Workflows"
    
    if [ -f ".github/workflows/backend-ci-cd.yml" ]; then
        print_success "Main CI/CD workflow found"
    else
        print_error "Main CI/CD workflow not found"
        exit 1
    fi
    
    if [ -f ".github/workflows/backend-security.yml" ]; then
        print_success "Security workflow found"
    else
        print_error "Security workflow not found"
        exit 1
    fi
    
    if [ -f ".github/workflows/backend-staging.yml" ]; then
        print_success "Staging workflow found"
    else
        print_error "Staging workflow not found"
        exit 1
    fi
}

# Validate AWS configuration
validate_aws_config() {
    print_header "Validating AWS Configuration"
    
    if [ -f "aws/ecs-task-definition.json" ]; then
        print_success "ECS task definition found"
    else
        print_warning "ECS task definition not found"
    fi
    
    # Check AWS credentials if available
    if aws sts get-caller-identity &> /dev/null; then
        print_success "AWS credentials configured"
        aws_account=$(aws sts get-caller-identity --query Account --output text)
        print_success "AWS Account: $aws_account"
    else
        print_warning "AWS credentials not configured"
    fi
}

# Generate environment setup instructions
generate_setup_instructions() {
    print_header "GitHub Actions Setup Instructions"
    
    cat << EOF

## 🔧 Required GitHub Secrets

Add the following secrets to your GitHub repository:

### AWS Configuration
- \`AWS_ACCESS_KEY_ID\`: AWS access key for ECS deployment
- \`AWS_SECRET_ACCESS_KEY\`: AWS secret key for ECS deployment

### Notifications
- \`SLACK_WEBHOOK_URL\`: Slack webhook for deployment notifications

### Security Scanning
- \`SNYK_TOKEN\`: Snyk token for container security scanning

## 🏗️ AWS ECS Setup

1. Create ECS cluster:
   \`\`\`bash
   aws ecs create-cluster --cluster-name ecommerce-cluster
   \`\`\`

2. Create ECS service:
   \`\`\`bash
   aws ecs create-service --cluster ecommerce-cluster --service-name ecommerce-backend-service --task-definition ecommerce-backend-task
   \`\`\`

3. Update task definition with your image URI:
   \`\`\`bash
   aws ecs register-task-definition --cli-input-json file://aws/ecs-task-definition.json
   \`\`\`

## 🐳 Docker Registry Setup

1. Enable GitHub Container Registry (GHCR)
2. Configure repository permissions
3. Update image names in workflows

## 📊 Monitoring Setup

1. Configure CloudWatch logs
2. Set up Slack notifications
3. Configure health checks

EOF
}

# Main setup function
main() {
    print_header "GitHub Actions Workflow Setup"
    
    check_environment
    check_tools
    install_dependencies
    run_local_tests
    run_security_scans
    test_docker_build
    check_workflows
    validate_aws_config
    generate_setup_instructions
    
    print_success "Setup completed successfully!"
    print_warning "Remember to configure GitHub secrets and AWS resources before running workflows."
}

# Run main function
main "$@"
