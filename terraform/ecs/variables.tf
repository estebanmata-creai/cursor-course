# =============================================================================
# Variables for ECS Configuration
# =============================================================================

# =============================================================================
# General Configuration
# =============================================================================

variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "ecommerce"
}

variable "environment" {
  description = "Environment name (dev, staging, production)"
  type        = string
  default     = "production"
  
  validation {
    condition     = contains(["dev", "staging", "production"], var.environment)
    error_message = "Environment must be one of: dev, staging, production."
  }
}

variable "owner" {
  description = "Owner of the resources"
  type        = string
  default     = "DevOps Team"
}

variable "domain_name" {
  description = "Domain name for service discovery"
  type        = string
  default     = "example.com"
}

# =============================================================================
# Network Configuration
# =============================================================================

variable "vpc_id" {
  description = "ID of the VPC"
  type        = string
}

variable "private_subnet_ids" {
  description = "List of private subnet IDs"
  type        = list(string)
}

variable "backend_security_group_id" {
  description = "Security group ID for backend service"
  type        = string
}

variable "frontend_security_group_id" {
  description = "Security group ID for frontend service"
  type        = string
}

# =============================================================================
# Load Balancer Configuration
# =============================================================================

variable "backend_target_group_arn" {
  description = "Target group ARN for backend service"
  type        = string
}

variable "frontend_target_group_arn" {
  description = "Target group ARN for frontend service"
  type        = string
}

# =============================================================================
# Backend Configuration
# =============================================================================

variable "backend_image" {
  description = "Docker image for backend service"
  type        = string
  default     = "ghcr.io/your-org/ecommerce/backend:latest"
}

variable "backend_port" {
  description = "Port for backend service"
  type        = number
  default     = 8000
}

variable "backend_cpu" {
  description = "CPU units for backend task"
  type        = number
  default     = 1024
}

variable "backend_memory" {
  description = "Memory for backend task in MB"
  type        = number
  default     = 2048
}

variable "backend_desired_count" {
  description = "Desired number of backend tasks"
  type        = number
  default     = 2
}

variable "backend_log_level" {
  description = "Log level for backend service"
  type        = string
  default     = "INFO"
  
  validation {
    condition     = contains(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"], var.backend_log_level)
    error_message = "Log level must be one of: DEBUG, INFO, WARNING, ERROR, CRITICAL."
  }
}

# =============================================================================
# Frontend Configuration
# =============================================================================

variable "frontend_image" {
  description = "Docker image for frontend service"
  type        = string
  default     = "ghcr.io/your-org/ecommerce/frontend:latest"
}

variable "frontend_port" {
  description = "Port for frontend service"
  type        = number
  default     = 3000
}

variable "frontend_cpu" {
  description = "CPU units for frontend task"
  type        = number
  default     = 512
}

variable "frontend_memory" {
  description = "Memory for frontend task in MB"
  type        = number
  default     = 1024
}

variable "frontend_desired_count" {
  description = "Desired number of frontend tasks"
  type        = number
  default     = 2
}

# =============================================================================
# Auto Scaling Configuration - Backend
# =============================================================================

variable "backend_min_capacity" {
  description = "Minimum number of backend tasks"
  type        = number
  default     = 1
}

variable "backend_max_capacity" {
  description = "Maximum number of backend tasks"
  type        = number
  default     = 20
}

variable "backend_target_cpu_utilization" {
  description = "Target CPU utilization for backend auto scaling"
  type        = number
  default     = 70
}

variable "backend_target_memory_utilization" {
  description = "Target memory utilization for backend auto scaling"
  type        = number
  default     = 80
}

# =============================================================================
# Auto Scaling Configuration - Frontend
# =============================================================================

variable "frontend_min_capacity" {
  description = "Minimum number of frontend tasks"
  type        = number
  default     = 1
}

variable "frontend_max_capacity" {
  description = "Maximum number of frontend tasks"
  type        = number
  default     = 10
}

variable "frontend_target_cpu_utilization" {
  description = "Target CPU utilization for frontend auto scaling"
  type        = number
  default     = 70
}

variable "frontend_target_memory_utilization" {
  description = "Target memory utilization for frontend auto scaling"
  type        = number
  default     = 80
}

# =============================================================================
# Database Configuration
# =============================================================================

variable "database_url" {
  description = "Database connection URL"
  type        = string
  sensitive   = true
}

variable "redis_url" {
  description = "Redis connection URL"
  type        = string
  sensitive   = true
}

# =============================================================================
# Secrets Configuration
# =============================================================================

variable "secret_key_arn" {
  description = "ARN of the secret key in AWS Secrets Manager"
  type        = string
  sensitive   = true
}

variable "jwt_secret_key_arn" {
  description = "ARN of the JWT secret key in AWS Secrets Manager"
  type        = string
  sensitive   = true
}

# =============================================================================
# Logging Configuration
# =============================================================================

variable "log_retention_days" {
  description = "Log retention period in days"
  type        = number
  default     = 30
}

# =============================================================================
# Monitoring Configuration
# =============================================================================

variable "alarm_actions" {
  description = "List of ARNs to notify when alarm is triggered"
  type        = list(string)
  default     = []
}

# =============================================================================
# Rolling Deployment Configuration
# =============================================================================

variable "deployment_maximum_percent" {
  description = "Maximum percent of tasks during deployment"
  type        = number
  default     = 200
}

variable "deployment_minimum_healthy_percent" {
  description = "Minimum healthy percent of tasks during deployment"
  type        = number
  default     = 50
}

variable "deployment_circuit_breaker_enabled" {
  description = "Enable deployment circuit breaker"
  type        = bool
  default     = true
}

variable "deployment_circuit_breaker_rollback" {
  description = "Enable automatic rollback on deployment failure"
  type        = bool
  default     = true
}

# =============================================================================
# Health Check Configuration
# =============================================================================

variable "health_check_grace_period_seconds" {
  description = "Grace period for health checks in seconds"
  type        = number
  default     = 30
}

variable "health_check_interval" {
  description = "Health check interval in seconds"
  type        = number
  default     = 30
}

variable "health_check_timeout" {
  description = "Health check timeout in seconds"
  type        = number
  default     = 5
}

variable "health_check_retries" {
  description = "Number of health check retries"
  type        = number
  default     = 3
}

variable "health_check_start_period" {
  description = "Health check start period in seconds"
  type        = number
  default     = 60
}

# =============================================================================
# Service Discovery Configuration
# =============================================================================

variable "service_discovery_ttl" {
  description = "TTL for service discovery records"
  type        = number
  default     = 10
}

variable "service_discovery_routing_policy" {
  description = "Routing policy for service discovery"
  type        = string
  default     = "MULTIVALUE"
  
  validation {
    condition     = contains(["MULTIVALUE", "WEIGHTED"], var.service_discovery_routing_policy)
    error_message = "Routing policy must be one of: MULTIVALUE, WEIGHTED."
  }
}

# =============================================================================
# Tags
# =============================================================================

variable "additional_tags" {
  description = "Additional tags to apply to all resources"
  type        = map(string)
  default     = {}
}
