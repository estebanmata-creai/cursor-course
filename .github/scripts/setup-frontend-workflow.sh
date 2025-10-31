#!/bin/bash

# =============================================================================
# Frontend GitHub Actions Workflow Setup Script
# =============================================================================
# This script helps set up the GitHub Actions environment for the E-commerce Frontend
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
    
    # Check Node.js
    if command -v node &> /dev/null; then
        node_version=$(node --version)
        print_success "Node.js: $node_version"
    else
        print_error "Node.js not found"
        exit 1
    fi
    
    # Check pnpm
    if command -v pnpm &> /dev/null; then
        pnpm_version=$(pnpm --version)
        print_success "pnpm: $pnpm_version"
    else
        print_warning "pnpm not found, will install"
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

# Install dependencies
install_dependencies() {
    print_header "Installing Dependencies"
    
    cd frontend
    
    # Install pnpm if not available
    if ! command -v pnpm &> /dev/null; then
        npm install -g pnpm@8.15.0
    fi
    
    # Install dependencies
    pnpm install --frozen-lockfile
    
    print_success "Dependencies installed successfully"
    
    cd ..
}

# Run local tests
run_local_tests() {
    print_header "Running Local Tests"
    
    cd frontend
    
    # Run ESLint
    print_warning "Running ESLint..."
    pnpm lint
    
    # Run TypeScript check
    print_warning "Running TypeScript check..."
    pnpm exec tsc --noEmit
    
    # Run Jest tests
    print_warning "Running Jest tests..."
    pnpm test --coverage --watchAll=false
    
    print_success "All tests completed successfully"
    
    cd ..
}

# Run build
run_build() {
    print_header "Running Build"
    
    cd frontend
    
    # Run build
    print_warning "Running Vite build..."
    pnpm build
    
    # Check build output
    if [ -d "dist" ]; then
        build_size=$(du -sh dist | cut -f1)
        print_success "Build completed successfully. Size: $build_size"
    else
        print_error "Build failed - dist directory not found"
        exit 1
    fi
    
    cd ..
}

# Test Docker build
test_docker_build() {
    print_header "Testing Docker Build"
    
    cd frontend
    
    # Build development image
    print_warning "Building development image..."
    docker build -f Dockerfile.optimized --target development -t ecommerce-frontend-dev .
    
    # Build production image
    print_warning "Building production image..."
    docker build -f Dockerfile.optimized --target production -t ecommerce-frontend-prod .
    
    # Test images
    print_warning "Testing development image..."
    docker run --rm ecommerce-frontend-dev node --version
    
    print_warning "Testing production image..."
    docker run --rm ecommerce-frontend-prod nginx -v
    
    print_success "Docker builds completed successfully"
    
    cd ..
}

# Check GitHub Actions workflow files
check_workflows() {
    print_header "Checking GitHub Actions Workflows"
    
    if [ -f ".github/workflows/frontend-ci-cd.yml" ]; then
        print_success "Main CI/CD workflow found"
    else
        print_error "Main CI/CD workflow not found"
        exit 1
    fi
    
    if [ -f ".github/workflows/frontend-performance.yml" ]; then
        print_success "Performance workflow found"
    else
        print_error "Performance workflow not found"
        exit 1
    fi
}

# Validate AWS configuration
validate_aws_config() {
    print_header "Validating AWS Configuration"
    
    if [ -f "aws/s3-cloudfront-config.json" ]; then
        print_success "S3/CloudFront configuration found"
    else
        print_warning "S3/CloudFront configuration not found"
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

# Check configuration files
check_config_files() {
    print_header "Checking Configuration Files"
    
    cd frontend
    
    # Check package.json
    if [ -f "package.json" ]; then
        print_success "package.json found"
    else
        print_error "package.json not found"
        exit 1
    fi
    
    # Check Jest configuration
    if [ -f "jest.config.js" ]; then
        print_success "Jest configuration found"
    else
        print_warning "Jest configuration not found"
    fi
    
    # Check Lighthouse configuration
    if [ -f "lighthouserc.js" ]; then
        print_success "Lighthouse configuration found"
    else
        print_warning "Lighthouse configuration not found"
    fi
    
    # Check setupTests.ts
    if [ -f "src/setupTests.ts" ]; then
        print_success "Jest setup file found"
    else
        print_warning "Jest setup file not found"
    fi
    
    cd ..
}

# Generate setup instructions
generate_setup_instructions() {
    print_header "GitHub Actions Setup Instructions"
    
    cat << EOF

## 🔧 Required GitHub Secrets

Add the following secrets to your GitHub repository:

### AWS Configuration
- \`AWS_ACCESS_KEY_ID\`: AWS access key for S3/CloudFront deployment
- \`AWS_SECRET_ACCESS_KEY\`: AWS secret key for S3/CloudFront deployment

### Notifications
- \`SLACK_WEBHOOK_URL\`: Slack webhook for deployment notifications

### Security Scanning
- \`SNYK_TOKEN\`: Snyk token for security scanning

### Performance Testing
- \`LHCI_GITHUB_APP_TOKEN\`: Lighthouse CI GitHub integration token

## 🏗️ AWS S3/CloudFront Setup

1. Create S3 buckets:
   \`\`\`bash
   aws s3 mb s3://ecommerce-frontend-staging
   aws s3 mb s3://ecommerce-frontend-production
   \`\`\`

2. Configure S3 bucket policies:
   \`\`\`bash
   aws s3api put-bucket-policy --bucket ecommerce-frontend-staging --policy file://aws/s3-policy.json
   \`\`\`

3. Create CloudFront distributions:
   \`\`\`bash
   aws cloudfront create-distribution --distribution-config file://aws/cloudfront-config.json
   \`\`\`

## 🐳 Docker Registry Setup

1. Enable GitHub Container Registry (GHCR)
2. Configure repository permissions
3. Update image names in workflows

## 📊 Performance Monitoring Setup

1. Configure Lighthouse CI
2. Set up performance budgets
3. Configure bundle size limits
4. Set up performance monitoring

## 🧪 Testing Setup

1. Configure Jest for React testing
2. Set up ESLint for code quality
3. Configure TypeScript checking
4. Set up coverage reporting

EOF
}

# Main setup function
main() {
    print_header "Frontend GitHub Actions Workflow Setup"
    
    check_environment
    check_tools
    install_dependencies
    run_local_tests
    run_build
    test_docker_build
    check_workflows
    check_config_files
    validate_aws_config
    generate_setup_instructions
    
    print_success "Setup completed successfully!"
    print_warning "Remember to configure GitHub secrets and AWS resources before running workflows."
}

# Run main function
main "$@"
