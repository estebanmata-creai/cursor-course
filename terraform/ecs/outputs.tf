# =============================================================================
# Outputs for ECS Configuration
# =============================================================================

# =============================================================================
# ECS Cluster Outputs
# =============================================================================

output "cluster_id" {
  description = "ID of the ECS cluster"
  value       = aws_ecs_cluster.main.id
}

output "cluster_arn" {
  description = "ARN of the ECS cluster"
  value       = aws_ecs_cluster.main.arn
}

output "cluster_name" {
  description = "Name of the ECS cluster"
  value       = aws_ecs_cluster.main.name
}

# =============================================================================
# Backend Service Outputs
# =============================================================================

output "backend_service_id" {
  description = "ID of the backend ECS service"
  value       = aws_ecs_service.backend.id
}

output "backend_service_name" {
  description = "Name of the backend ECS service"
  value       = aws_ecs_service.backend.name
}

output "backend_service_arn" {
  description = "ARN of the backend ECS service"
  value       = aws_ecs_service.backend.id
}

output "backend_task_definition_arn" {
  description = "ARN of the backend task definition"
  value       = aws_ecs_task_definition.backend.arn
}

output "backend_task_definition_family" {
  description = "Family of the backend task definition"
  value       = aws_ecs_task_definition.backend.family
}

output "backend_task_definition_revision" {
  description = "Revision of the backend task definition"
  value       = aws_ecs_task_definition.backend.revision
}

# =============================================================================
# Frontend Service Outputs
# =============================================================================

output "frontend_service_id" {
  description = "ID of the frontend ECS service"
  value       = aws_ecs_service.frontend.id
}

output "frontend_service_name" {
  description = "Name of the frontend ECS service"
  value       = aws_ecs_service.frontend.name
}

output "frontend_service_arn" {
  description = "ARN of the frontend ECS service"
  value       = aws_ecs_service.frontend.id
}

output "frontend_task_definition_arn" {
  description = "ARN of the frontend task definition"
  value       = aws_ecs_task_definition.frontend.arn
}

output "frontend_task_definition_family" {
  description = "Family of the frontend task definition"
  value       = aws_ecs_task_definition.frontend.family
}

output "frontend_task_definition_revision" {
  description = "Revision of the frontend task definition"
  value       = aws_ecs_task_definition.frontend.revision
}

# =============================================================================
# Service Discovery Outputs
# =============================================================================

output "service_discovery_namespace_id" {
  description = "ID of the service discovery namespace"
  value       = aws_service_discovery_private_dns_namespace.main.id
}

output "service_discovery_namespace_arn" {
  description = "ARN of the service discovery namespace"
  value       = aws_service_discovery_private_dns_namespace.main.arn
}

output "service_discovery_namespace_name" {
  description = "Name of the service discovery namespace"
  value       = aws_service_discovery_private_dns_namespace.main.name
}

output "backend_service_discovery_arn" {
  description = "ARN of the backend service discovery"
  value       = aws_service_discovery_service.backend.arn
}

output "frontend_service_discovery_arn" {
  description = "ARN of the frontend service discovery"
  value       = aws_service_discovery_service.frontend.arn
}

# =============================================================================
# Auto Scaling Outputs
# =============================================================================

output "backend_autoscaling_target_arn" {
  description = "ARN of the backend auto scaling target"
  value       = aws_appautoscaling_target.backend.arn
}

output "frontend_autoscaling_target_arn" {
  description = "ARN of the frontend auto scaling target"
  value       = aws_appautoscaling_target.frontend.arn
}

# =============================================================================
# CloudWatch Log Groups
# =============================================================================

output "backend_log_group_name" {
  description = "Name of the backend CloudWatch log group"
  value       = aws_cloudwatch_log_group.backend_logs.name
}

output "backend_log_group_arn" {
  description = "ARN of the backend CloudWatch log group"
  value       = aws_cloudwatch_log_group.backend_logs.arn
}

output "frontend_log_group_name" {
  description = "Name of the frontend CloudWatch log group"
  value       = aws_cloudwatch_log_group.frontend_logs.name
}

output "frontend_log_group_arn" {
  description = "ARN of the frontend CloudWatch log group"
  value       = aws_cloudwatch_log_group.frontend_logs.arn
}

output "ecs_execute_command_log_group_name" {
  description = "Name of the ECS execute command CloudWatch log group"
  value       = aws_cloudwatch_log_group.ecs_execute_command.name
}

output "ecs_execute_command_log_group_arn" {
  description = "ARN of the ECS execute command CloudWatch log group"
  value       = aws_cloudwatch_log_group.ecs_execute_command.arn
}

# =============================================================================
# IAM Roles
# =============================================================================

output "ecs_execution_role_arn" {
  description = "ARN of the ECS execution role"
  value       = aws_iam_role.ecs_execution_role.arn
}

output "ecs_task_role_arn" {
  description = "ARN of the ECS task role"
  value       = aws_iam_role.ecs_task_role.arn
}

# =============================================================================
# Service URLs
# =============================================================================

output "backend_service_url" {
  description = "URL of the backend service"
  value       = "http://backend.${var.environment}.${var.domain_name}:${var.backend_port}"
}

output "frontend_service_url" {
  description = "URL of the frontend service"
  value       = "http://frontend.${var.environment}.${var.domain_name}:${var.frontend_port}"
}

# =============================================================================
# Deployment Information
# =============================================================================

output "deployment_configuration" {
  description = "Deployment configuration for both services"
  value = {
    backend = {
      maximum_percent         = var.deployment_maximum_percent
      minimum_healthy_percent = var.deployment_minimum_healthy_percent
      circuit_breaker_enabled = var.deployment_circuit_breaker_enabled
      circuit_breaker_rollback = var.deployment_circuit_breaker_rollback
    }
    frontend = {
      maximum_percent         = var.deployment_maximum_percent
      minimum_healthy_percent = var.deployment_minimum_healthy_percent
      circuit_breaker_enabled = var.deployment_circuit_breaker_enabled
      circuit_breaker_rollback = var.deployment_circuit_breaker_rollback
    }
  }
}

# =============================================================================
# Health Check Information
# =============================================================================

output "health_check_configuration" {
  description = "Health check configuration for both services"
  value = {
    grace_period_seconds = var.health_check_grace_period_seconds
    interval            = var.health_check_interval
    timeout             = var.health_check_timeout
    retries             = var.health_check_retries
    start_period        = var.health_check_start_period
  }
}

# =============================================================================
# Auto Scaling Information
# =============================================================================

output "autoscaling_configuration" {
  description = "Auto scaling configuration for both services"
  value = {
    backend = {
      min_capacity = var.backend_min_capacity
      max_capacity = var.backend_max_capacity
      target_cpu_utilization = var.backend_target_cpu_utilization
      target_memory_utilization = var.backend_target_memory_utilization
    }
    frontend = {
      min_capacity = var.frontend_min_capacity
      max_capacity = var.frontend_max_capacity
      target_cpu_utilization = var.frontend_target_cpu_utilization
      target_memory_utilization = var.frontend_target_memory_utilization
    }
  }
}

# =============================================================================
# Service Discovery Information
# =============================================================================

output "service_discovery_configuration" {
  description = "Service discovery configuration"
  value = {
    namespace_name = aws_service_discovery_private_dns_namespace.main.name
    ttl           = var.service_discovery_ttl
    routing_policy = var.service_discovery_routing_policy
    backend_service = aws_service_discovery_service.backend.name
    frontend_service = aws_service_discovery_service.frontend.name
  }
}

# =============================================================================
# Monitoring Information
# =============================================================================

output "monitoring_configuration" {
  description = "Monitoring configuration"
  value = {
    log_retention_days = var.log_retention_days
    alarm_actions = var.alarm_actions
    backend_alarms = [
      aws_cloudwatch_metric_alarm.backend_cpu_high.name,
      aws_cloudwatch_metric_alarm.backend_memory_high.name,
      aws_cloudwatch_metric_alarm.backend_task_count_low.name
    ]
    frontend_alarms = [
      aws_cloudwatch_metric_alarm.frontend_cpu_high.name,
      aws_cloudwatch_metric_alarm.frontend_memory_high.name,
      aws_cloudwatch_metric_alarm.frontend_task_count_low.name
    ]
  }
}

# =============================================================================
# Environment Information
# =============================================================================

output "environment_info" {
  description = "Environment information"
  value = {
    project_name = var.project_name
    environment  = var.environment
    domain_name  = var.domain_name
    owner        = var.owner
  }
}
