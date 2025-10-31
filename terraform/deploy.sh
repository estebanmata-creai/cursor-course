#!/bin/bash

# =============================================================================
# E-commerce Infrastructure Deployment Script
# =============================================================================
# This script automates the deployment of the e-commerce infrastructure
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

# Check prerequisites
check_prerequisites() {
    print_header "Checking Prerequisites"
    
    # Check if Terraform is installed
    if command -v terraform &> /dev/null; then
        terraform_version=$(terraform --version | head -n1)
        print_success "Terraform: $terraform_version"
    else
        print_error "Terraform is not installed"
        print_warning "Please install Terraform: https://www.terraform.io/downloads.html"
        exit 1
    fi
    
    # Check if AWS CLI is installed
    if command -v aws &> /dev/null; then
        aws_version=$(aws --version)
        print_success "AWS CLI: $aws_version"
    else
        print_error "AWS CLI is not installed"
        print_warning "Please install AWS CLI: https://aws.amazon.com/cli/"
        exit 1
    fi
    
    # Check AWS credentials
    if aws sts get-caller-identity &> /dev/null; then
        aws_account=$(aws sts get-caller-identity --query Account --output text)
        aws_region=$(aws configure get region)
        print_success "AWS Account: $aws_account"
        print_success "AWS Region: $aws_region"
    else
        print_error "AWS credentials not configured"
        print_warning "Please configure AWS credentials: aws configure"
        exit 1
    fi
}

# Initialize Terraform
init_terraform() {
    print_header "Initializing Terraform"
    
    # Initialize Terraform
    terraform init
    
    # Validate configuration
    terraform validate
    
    print_success "Terraform initialized successfully"
}

# Plan deployment
plan_deployment() {
    print_header "Planning Deployment"
    
    # Create plan
    terraform plan -out=tfplan
    
    print_success "Deployment plan created"
}

# Deploy infrastructure
deploy_infrastructure() {
    print_header "Deploying Infrastructure"
    
    # Apply configuration
    terraform apply tfplan
    
    print_success "Infrastructure deployed successfully"
}

# Show outputs
show_outputs() {
    print_header "Deployment Outputs"
    
    # Show all outputs
    terraform output
    
    print_success "Deployment completed successfully!"
}

# Cleanup
cleanup() {
    print_header "Cleaning Up"
    
    # Remove plan file
    rm -f tfplan
    
    print_success "Cleanup completed"
}

# Show usage
show_usage() {
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  init     Initialize Terraform"
    echo "  plan     Plan the deployment"
    echo "  apply    Apply the configuration"
    echo "  destroy  Destroy the infrastructure"
    echo "  output   Show outputs"
    echo "  help     Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 init     # Initialize Terraform"
    echo "  $0 plan     # Plan the deployment"
    echo "  $0 apply    # Apply the configuration"
    echo "  $0 destroy  # Destroy the infrastructure"
}

# Main function
main() {
    case "${1:-help}" in
        "init")
            check_prerequisites
            init_terraform
            ;;
        "plan")
            check_prerequisites
            init_terraform
            plan_deployment
            ;;
        "apply")
            check_prerequisites
            init_terraform
            plan_deployment
            deploy_infrastructure
            show_outputs
            cleanup
            ;;
        "destroy")
            check_prerequisites
            print_warning "This will destroy all infrastructure!"
            read -p "Are you sure? (yes/no): " confirm
            if [ "$confirm" = "yes" ]; then
                terraform destroy
                print_success "Infrastructure destroyed"
            else
                print_warning "Destroy cancelled"
            fi
            ;;
        "output")
            terraform output
            ;;
        "help"|*)
            show_usage
            ;;
    esac
}

# Run main function
main "$@"
