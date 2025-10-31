# =============================================================================
# Variables for Redis Module
# =============================================================================

variable "name_prefix" {
  description = "Name prefix for all resources"
  type        = string
}

variable "vpc_id" {
  description = "ID of the VPC"
  type        = string
}

variable "subnet_ids" {
  description = "List of subnet IDs for the ElastiCache subnet group"
  type        = list(string)
}

variable "security_group_ids" {
  description = "List of security group IDs for the ElastiCache replication group"
  type        = list(string)
}

# =============================================================================
# Node Configuration
# =============================================================================

variable "node_type" {
  description = "Node type for the ElastiCache cluster"
  type        = string
  default     = "cache.t3.micro"
}

variable "port" {
  description = "Port for Redis"
  type        = number
  default     = 6379
}

variable "num_cache_clusters" {
  description = "Number of cache clusters"
  type        = number
  default     = 1
}

# =============================================================================
# Engine Configuration
# =============================================================================

variable "engine_version" {
  description = "Redis engine version"
  type        = string
  default     = "7.0"
}

# =============================================================================
# High Availability Configuration
# =============================================================================

variable "automatic_failover_enabled" {
  description = "Enable automatic failover"
  type        = bool
  default     = false
}

variable "multi_az_enabled" {
  description = "Enable Multi-AZ"
  type        = bool
  default     = false
}

# =============================================================================
# Snapshot Configuration
# =============================================================================

variable "snapshot_retention_limit" {
  description = "Snapshot retention limit in days"
  type        = number
  default     = 5
}

variable "snapshot_window" {
  description = "Snapshot window"
  type        = string
  default     = "03:00-05:00"
}

variable "snapshot_arns" {
  description = "List of snapshot ARNs"
  type        = list(string)
  default     = []
}

# =============================================================================
# Backup Configuration
# =============================================================================

variable "backup_retention_limit" {
  description = "Backup retention limit in days"
  type        = number
  default     = 1
}

variable "backup_window" {
  description = "Backup window"
  type        = string
  default     = "03:00-05:00"
}

# =============================================================================
# Logging Configuration
# =============================================================================

variable "log_retention_days" {
  description = "Log retention period in days"
  type        = number
  default     = 7
}

# =============================================================================
# Maintenance Configuration
# =============================================================================

variable "maintenance_window" {
  description = "Maintenance window"
  type        = string
  default     = "sun:05:00-sun:06:00"
}

variable "auto_minor_version_upgrade" {
  description = "Enable automatic minor version upgrades"
  type        = bool
  default     = true
}

# =============================================================================
# Security Configuration
# =============================================================================

variable "at_rest_encryption_enabled" {
  description = "Enable encryption at rest"
  type        = bool
  default     = true
}

variable "transit_encryption_enabled" {
  description = "Enable encryption in transit"
  type        = bool
  default     = true
}

variable "auth_token" {
  description = "Auth token for Redis"
  type        = string
  default     = null
  sensitive   = true
}

# =============================================================================
# Notification Configuration
# =============================================================================

variable "notification_topic_arn" {
  description = "SNS topic ARN for notifications"
  type        = string
  default     = null
}

# =============================================================================
# CloudWatch Alarms
# =============================================================================

variable "enable_cloudwatch_alarms" {
  description = "Enable CloudWatch alarms"
  type        = bool
  default     = true
}

variable "alarm_actions" {
  description = "List of ARNs to notify when alarm is triggered"
  type        = list(string)
  default     = []
}

# =============================================================================
# Tags
# =============================================================================

variable "tags" {
  description = "A map of tags to assign to the resource"
  type        = map(string)
  default     = {}
}
