# =============================================================================
# Variables for Security Groups Module
# =============================================================================

variable "name_prefix" {
  description = "Name prefix for all resources"
  type        = string
}

variable "vpc_id" {
  description = "ID of the VPC"
  type        = string
}

variable "vpc_cidr" {
  description = "CIDR block of the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "alb_ingress_cidr_blocks" {
  description = "CIDR blocks allowed to access ALB"
  type        = list(string)
  default     = ["0.0.0.0/0"]
}

variable "alb_ingress_ports" {
  description = "Ports allowed for ALB ingress"
  type        = list(number)
  default     = [80, 443]
}

variable "ecs_ingress_ports" {
  description = "Ports allowed for ECS ingress"
  type        = list(number)
  default     = [8000]
}

variable "rds_ingress_ports" {
  description = "Ports allowed for RDS ingress"
  type        = list(number)
  default     = [5432]
}

variable "redis_ingress_ports" {
  description = "Ports allowed for Redis ingress"
  type        = list(number)
  default     = [6379]
}

variable "enable_bastion" {
  description = "Enable bastion host security group"
  type        = bool
  default     = false
}

variable "bastion_ingress_cidr_blocks" {
  description = "CIDR blocks allowed to access bastion host"
  type        = list(string)
  default     = ["0.0.0.0/0"]
}

variable "enable_vpc_endpoints" {
  description = "Enable VPC endpoints security group"
  type        = bool
  default     = false
}

variable "tags" {
  description = "A map of tags to assign to the resource"
  type        = map(string)
  default     = {}
}
