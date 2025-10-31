# =============================================================================
# Outputs for E-commerce AWS Infrastructure
# =============================================================================

# =============================================================================
# VPC Outputs
# =============================================================================

output "vpc_id" {
  description = "ID of the VPC"
  value       = module.vpc.vpc_id
}

output "vpc_cidr_block" {
  description = "CIDR block of the VPC"
  value       = module.vpc.vpc_cidr_block
}

output "private_subnets" {
  description = "List of IDs of private subnets"
  value       = module.vpc.private_subnets
}

output "public_subnets" {
  description = "List of IDs of public subnets"
  value       = module.vpc.public_subnets
}

output "internet_gateway_id" {
  description = "ID of the Internet Gateway"
  value       = module.vpc.internet_gateway_id
}

output "nat_gateway_ids" {
  description = "List of IDs of NAT Gateways"
  value       = module.vpc.nat_gateway_ids
}

output "nat_public_ips" {
  description = "List of public Elastic IPs of NAT Gateways"
  value       = module.vpc.nat_public_ips
}

# =============================================================================
# Security Group Outputs
# =============================================================================

output "alb_security_group_id" {
  description = "ID of the ALB security group"
  value       = module.security_groups.alb_security_group_id
}

output "ecs_security_group_id" {
  description = "ID of the ECS security group"
  value       = module.security_groups.ecs_security_group_id
}

output "rds_security_group_id" {
  description = "ID of the RDS security group"
  value       = module.security_groups.rds_security_group_id
}

output "redis_security_group_id" {
  description = "ID of the Redis security group"
  value       = module.security_groups.redis_security_group_id
}

# =============================================================================
# ALB Outputs
# =============================================================================

output "alb_id" {
  description = "ID of the load balancer"
  value       = module.alb.alb_id
}

output "alb_arn" {
  description = "ARN of the load balancer"
  value       = module.alb.alb_arn
}

output "alb_dns_name" {
  description = "DNS name of the load balancer"
  value       = module.alb.alb_dns_name
}

output "alb_zone_id" {
  description = "Zone ID of the load balancer"
  value       = module.alb.alb_zone_id
}

output "target_group_arn" {
  description = "ARN of the target group"
  value       = module.alb.target_group_arn
}

output "http_listener_arn" {
  description = "ARN of the HTTP listener"
  value       = module.alb.http_listener_arn
}

output "https_listener_arn" {
  description = "ARN of the HTTPS listener"
  value       = module.alb.https_listener_arn
}

# =============================================================================
# ECS Outputs
# =============================================================================

output "ecs_cluster_id" {
  description = "ID of the ECS cluster"
  value       = module.ecs.cluster_id
}

output "ecs_cluster_arn" {
  description = "ARN of the ECS cluster"
  value       = module.ecs.cluster_arn
}

output "ecs_cluster_name" {
  description = "Name of the ECS cluster"
  value       = module.ecs.cluster_name
}

output "ecs_service_id" {
  description = "ID of the ECS service"
  value       = module.ecs.service_id
}

output "ecs_service_name" {
  description = "Name of the ECS service"
  value       = module.ecs.service_name
}

output "ecs_service_arn" {
  description = "ARN of the ECS service"
  value       = module.ecs.service_arn
}

output "task_definition_arn" {
  description = "ARN of the task definition"
  value       = module.ecs.task_definition_arn
}

output "task_definition_family" {
  description = "Family of the task definition"
  value       = module.ecs.task_definition_family
}

output "task_definition_revision" {
  description = "Revision of the task definition"
  value       = module.ecs.task_definition_revision
}

# =============================================================================
# RDS Outputs
# =============================================================================

output "rds_instance_id" {
  description = "ID of the RDS instance"
  value       = module.rds.db_instance_id
}

output "rds_instance_arn" {
  description = "ARN of the RDS instance"
  value       = module.rds.db_instance_arn
}

output "rds_endpoint" {
  description = "RDS instance endpoint"
  value       = module.rds.db_instance_endpoint
}

output "rds_port" {
  description = "RDS instance port"
  value       = module.rds.db_instance_port
}

output "rds_address" {
  description = "The hostname of the RDS instance"
  value       = module.rds.db_instance_address
}

output "rds_name" {
  description = "The database name"
  value       = module.rds.db_instance_name
}

output "rds_username" {
  description = "The master username for the database"
  value       = module.rds.db_instance_username
  sensitive   = true
}

output "rds_password" {
  description = "The database password"
  value       = module.rds.db_instance_password
  sensitive   = true
}

# =============================================================================
# Redis Outputs
# =============================================================================

output "redis_replication_group_id" {
  description = "ID of the ElastiCache replication group"
  value       = module.redis.replication_group_id
}

output "redis_replication_group_arn" {
  description = "ARN of the ElastiCache replication group"
  value       = module.redis.replication_group_arn
}

output "redis_endpoint" {
  description = "Redis primary endpoint"
  value       = module.redis.primary_endpoint_address
}

output "redis_port" {
  description = "Redis port"
  value       = module.redis.port
}

output "redis_reader_endpoint" {
  description = "Redis reader endpoint"
  value       = module.redis.reader_endpoint_address
}

# =============================================================================
# CloudWatch Log Groups
# =============================================================================

output "ecs_log_group_name" {
  description = "Name of the ECS CloudWatch log group"
  value       = aws_cloudwatch_log_group.ecs_logs.name
}

output "ecs_log_group_arn" {
  description = "ARN of the ECS CloudWatch log group"
  value       = aws_cloudwatch_log_group.ecs_logs.arn
}

output "rds_log_group_name" {
  description = "Name of the RDS CloudWatch log group"
  value       = aws_cloudwatch_log_group.rds_logs.name
}

output "rds_log_group_arn" {
  description = "ARN of the RDS CloudWatch log group"
  value       = aws_cloudwatch_log_group.rds_logs.arn
}

output "vpc_flow_logs_group_name" {
  description = "Name of the VPC flow logs CloudWatch log group"
  value       = aws_cloudwatch_log_group.vpc_flow_logs.name
}

output "vpc_flow_logs_group_arn" {
  description = "ARN of the VPC flow logs CloudWatch log group"
  value       = aws_cloudwatch_log_group.vpc_flow_logs.arn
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

output "rds_enhanced_monitoring_role_arn" {
  description = "ARN of the RDS enhanced monitoring role"
  value       = aws_iam_role.rds_enhanced_monitoring.arn
}

# =============================================================================
# Application URLs
# =============================================================================

output "application_url" {
  description = "URL of the application"
  value       = "http://${module.alb.alb_dns_name}"
}

output "application_url_https" {
  description = "HTTPS URL of the application"
  value       = var.ssl_certificate_arn != null ? "https://${module.alb.alb_dns_name}" : null
}

# =============================================================================
# Database Connection Strings
# =============================================================================

output "database_url" {
  description = "Database connection URL"
  value       = "postgresql://${local.db_username}:${random_password.db_password.result}@${module.rds.db_instance_endpoint}:${local.db_port}/${local.db_name}"
  sensitive   = true
}

output "redis_url" {
  description = "Redis connection URL"
  value       = "redis://:${random_password.redis_password.result}@${module.redis.primary_endpoint_address}:6379/0"
  sensitive   = true
}

# =============================================================================
# Environment Information
# =============================================================================

output "environment" {
  description = "Environment name"
  value       = var.environment
}

output "project_name" {
  description = "Project name"
  value       = var.project_name
}

output "aws_region" {
  description = "AWS region"
  value       = var.aws_region
}

# =============================================================================
# Cost Information
# =============================================================================

output "estimated_monthly_cost" {
  description = "Estimated monthly cost in USD"
  value       = "~$50-100 (varies based on usage)"
}

# =============================================================================
# Security Information
# =============================================================================

output "security_notes" {
  description = "Important security notes"
  value       = [
    "Database passwords are stored in AWS Secrets Manager",
    "All traffic is encrypted in transit",
    "Security groups follow least privilege principle",
    "VPC flow logs are enabled for monitoring",
    "CloudWatch alarms are configured for monitoring"
  ]
}
