#!/bin/bash

# =============================================================================
# ECS Infrastructure Deployment Script
# =============================================================================
# This script automates the deployment of the ECS infrastructure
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

# Check required variables
check_variables() {
    print_header "Checking Required Variables"
    
    # Check if terraform.tfvars exists
    if [ ! -f "terraform.tfvars" ]; then
        print_error "terraform.tfvars file not found"
        print_warning "Please copy terraform.tfvars.example to terraform.tfvars and configure it"
        exit 1
    fi
    
    # Check required variables
    required_vars=(
        "project_name"
        "environment"
        "vpc_id"
        "private_subnet_ids"
        "backend_security_group_id"
        "frontend_security_group_id"
        "backend_target_group_arn"
        "frontend_target_group_arn"
    )
    
    for var in "${required_vars[@]}"; do
        if ! grep -q "^${var}" terraform.tfvars; then
            print_error "Required variable $var not found in terraform.tfvars"
            exit 1
        fi
    done
    
    print_success "All required variables found"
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
    print_header "Planning ECS Deployment"
    
    # Create plan
    terraform plan -out=tfplan
    
    print_success "ECS deployment plan created"
}

# Deploy infrastructure
deploy_infrastructure() {
    print_header "Deploying ECS Infrastructure"
    
    # Apply configuration
    terraform apply tfplan
    
    print_success "ECS infrastructure deployed successfully"
}

# Verify deployment
verify_deployment() {
    print_header "Verifying Deployment"
    
    # Get cluster name from output
    cluster_name=$(terraform output -raw cluster_name)
    
    # Check ECS cluster
    print_warning "Checking ECS cluster..."
    if aws ecs describe-clusters --clusters "$cluster_name" --query 'clusters[0].status' --output text | grep -q "ACTIVE"; then
        print_success "ECS cluster is active"
    else
        print_error "ECS cluster is not active"
        exit 1
    fi
    
    # Check backend service
    print_warning "Checking backend service..."
    backend_service_name=$(terraform output -raw backend_service_name)
    if aws ecs describe-services --cluster "$cluster_name" --services "$backend_service_name" --query 'services[0].status' --output text | grep -q "ACTIVE"; then
        print_success "Backend service is active"
    else
        print_error "Backend service is not active"
        exit 1
    fi
    
    # Check frontend service
    print_warning "Checking frontend service..."
    frontend_service_name=$(terraform output -raw frontend_service_name)
    if aws ecs describe-services --cluster "$cluster_name" --services "$frontend_service_name" --query 'services[0].status' --output text | grep -q "ACTIVE"; then
        print_success "Frontend service is active"
    else
        print_error "Frontend service is not active"
        exit 1
    fi
    
    # Check service discovery
    print_warning "Checking service discovery..."
    namespace_id=$(terraform output -raw service_discovery_namespace_id)
    if aws servicediscovery describe-namespace --id "$namespace_id" --query 'Namespace.Status' --output text | grep -q "ACTIVE"; then
        print_success "Service discovery namespace is active"
    else
        print_error "Service discovery namespace is not active"
        exit 1
    fi
}

# Show outputs
show_outputs() {
    print_header "ECS Deployment Outputs"
    
    # Show all outputs
    terraform output
    
    print_success "ECS deployment completed successfully!"
    
    # Show service URLs
    echo ""
    print_header "Service Information"
    echo "Backend Service URL: $(terraform output -raw backend_service_url)"
    echo "Frontend Service URL: $(terraform output -raw frontend_service_url)"
    echo "Cluster Name: $(terraform output -raw cluster_name)"
    echo "Namespace: $(terraform output -raw service_discovery_namespace_name)"
}

# Update service
update_service() {
    local service_name=$1
    local task_definition=$2
    
    print_header "Updating $service_name Service"
    
    cluster_name=$(terraform output -raw cluster_name)
    
    # Update service
    aws ecs update-service \
        --cluster "$cluster_name" \
        --service "$service_name" \
        --task-definition "$task_definition"
    
    print_success "$service_name service updated"
}

# Scale service
scale_service() {
    local service_name=$1
    local desired_count=$2
    
    print_header "Scaling $service_name Service to $desired_count"
    
    cluster_name=$(terraform output -raw cluster_name)
    
    # Update service
    aws ecs update-service \
        --cluster "$cluster_name" \
        --service "$service_name" \
        --desired-count "$desired_count"
    
    print_success "$service_name service scaled to $desired_count"
}

# Show service status
show_status() {
    print_header "ECS Service Status"
    
    cluster_name=$(terraform output -raw cluster_name)
    backend_service_name=$(terraform output -raw backend_service_name)
    frontend_service_name=$(terraform output -raw frontend_service_name)
    
    echo "Cluster: $cluster_name"
    echo ""
    
    # Backend service status
    echo "Backend Service: $backend_service_name"
    aws ecs describe-services \
        --cluster "$cluster_name" \
        --services "$backend_service_name" \
        --query 'services[0].{Status:status,RunningCount:runningCount,DesiredCount:desiredCount,TaskDefinition:taskDefinition}' \
        --output table
    
    echo ""
    
    # Frontend service status
    echo "Frontend Service: $frontend_service_name"
    aws ecs describe-services \
        --cluster "$cluster_name" \
        --services "$frontend_service_name" \
        --query 'services[0].{Status:status,RunningCount:runningCount,DesiredCount:desiredCount,TaskDefinition:taskDefinition}' \
        --output table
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
    echo "Usage: $0 [COMMAND] [OPTIONS]"
    echo ""
    echo "Commands:"
    echo "  init     Initialize Terraform"
    echo "  plan     Plan the deployment"
    echo "  apply    Apply the configuration"
    echo "  destroy  Destroy the infrastructure"
    echo "  status   Show service status"
    echo "  update   Update a service"
    echo "  scale    Scale a service"
    echo "  help     Show this help message"
    echo ""
    echo "Options:"
    echo "  --service-name    Service name for update/scale commands"
    echo "  --task-definition Task definition for update command"
    echo "  --desired-count   Desired count for scale command"
    echo ""
    echo "Examples:"
    echo "  $0 init                    # Initialize Terraform"
    echo "  $0 plan                    # Plan the deployment"
    echo "  $0 apply                   # Apply the configuration"
    echo "  $0 status                  # Show service status"
    echo "  $0 update --service-name backend --task-definition backend:2"
    echo "  $0 scale --service-name backend --desired-count 5"
}

# Main function
main() {
    case "${1:-help}" in
        "init")
            check_prerequisites
            check_variables
            init_terraform
            ;;
        "plan")
            check_prerequisites
            check_variables
            init_terraform
            plan_deployment
            ;;
        "apply")
            check_prerequisites
            check_variables
            init_terraform
            plan_deployment
            deploy_infrastructure
            verify_deployment
            show_outputs
            cleanup
            ;;
        "destroy")
            check_prerequisites
            print_warning "This will destroy all ECS infrastructure!"
            read -p "Are you sure? (yes/no): " confirm
            if [ "$confirm" = "yes" ]; then
                terraform destroy
                print_success "ECS infrastructure destroyed"
            else
                print_warning "Destroy cancelled"
            fi
            ;;
        "status")
            show_status
            ;;
        "update")
            service_name=""
            task_definition=""
            while [[ $# -gt 0 ]]; do
                case $1 in
                    --service-name)
                        service_name="$2"
                        shift 2
                        ;;
                    --task-definition)
                        task_definition="$2"
                        shift 2
                        ;;
                    *)
                        shift
                        ;;
                esac
            done
            
            if [ -z "$service_name" ] || [ -z "$task_definition" ]; then
                print_error "Service name and task definition are required"
                exit 1
            fi
            
            update_service "$service_name" "$task_definition"
            ;;
        "scale")
            service_name=""
            desired_count=""
            while [[ $# -gt 0 ]]; do
                case $1 in
                    --service-name)
                        service_name="$2"
                        shift 2
                        ;;
                    --desired-count)
                        desired_count="$2"
                        shift 2
                        ;;
                    *)
                        shift
                        ;;
                esac
            done
            
            if [ -z "$service_name" ] || [ -z "$desired_count" ]; then
                print_error "Service name and desired count are required"
                exit 1
            fi
            
            scale_service "$service_name" "$desired_count"
            ;;
        "help"|*)
            show_usage
            ;;
    esac
}

# Run main function
main "$@"
