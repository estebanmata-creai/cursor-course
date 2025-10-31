# 🚀 ECS Configuration for E-commerce Application

This Terraform configuration provides a complete ECS setup for the e-commerce application, including task definitions for backend and frontend services, service discovery, auto-scaling policies, health checks, and rolling deployments.

## 📋 Architecture Overview

### **🏗️ ECS Components**

- **ECS Cluster**: Fargate cluster with container insights
- **Backend Service**: FastAPI/Python backend service
- **Frontend Service**: React/Node.js frontend service
- **Service Discovery**: Cloud Map for internal service communication
- **Auto Scaling**: CPU and memory-based scaling policies
- **Health Checks**: Comprehensive health monitoring
- **Rolling Deployments**: Zero-downtime deployments

### **🔧 Key Features**

- **Service Discovery**: Internal service communication via Cloud Map
- **Auto Scaling**: Dynamic scaling based on CPU and memory utilization
- **Health Checks**: Container and service-level health monitoring
- **Rolling Deployments**: Blue-green deployment with circuit breakers
- **Monitoring**: CloudWatch alarms and logging
- **Security**: IAM roles with least privilege access

## 🚀 Quick Start

### **Prerequisites**

1. **AWS CLI** configured with appropriate credentials
2. **Terraform** >= 1.0 installed
3. **VPC and ALB** infrastructure already deployed
4. **RDS and Redis** databases configured
5. **Secrets** stored in AWS Secrets Manager

### **1. Configure Variables**

```bash
# Copy example variables
cp terraform.tfvars.example terraform.tfvars

# Edit with your values
vim terraform.tfvars
```

### **2. Deploy ECS Infrastructure**

```bash
# Initialize Terraform
terraform init

# Plan deployment
terraform plan

# Apply configuration
terraform apply
```

### **3. Verify Deployment**

```bash
# Check ECS cluster
aws ecs describe-clusters --clusters ecommerce-production-cluster

# Check services
aws ecs list-services --cluster ecommerce-production-cluster

# Check service discovery
aws servicediscovery list-services --namespace-id <namespace-id>
```

## 🔧 Configuration Details

### **ECS Cluster Configuration**

```hcl
resource "aws_ecs_cluster" "main" {
  name = "ecommerce-production-cluster"

  setting {
    name  = "containerInsights"
    value = "enabled"
  }

  configuration {
    execute_command_configuration {
      logging = "OVERRIDE"
      log_configuration {
        cloud_watch_log_group_name = aws_cloudwatch_log_group.ecs_execute_command.name
      }
    }
  }
}
```

**Features:**
- **Container Insights**: Enhanced monitoring and debugging
- **Execute Command**: Remote access to containers
- **CloudWatch Logging**: Centralized log management

### **Backend Task Definition**

```hcl
resource "aws_ecs_task_definition" "backend" {
  family                   = "ecommerce-production-backend-task"
  network_mode            = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                     = 1024
  memory                  = 2048
  execution_role_arn      = aws_iam_role.ecs_execution_role.arn
  task_role_arn          = aws_iam_role.ecs_task_role.arn

  container_definitions = jsonencode([
    {
      name  = "backend"
      image = "ghcr.io/your-org/ecommerce/backend:latest"
      portMappings = [{ containerPort = 8000, protocol = "tcp" }]
      environment = [
        { name = "ENVIRONMENT", value = "production" },
        { name = "DATABASE_URL", value = var.database_url }
      ]
      secrets = [
        { name = "SECRET_KEY", valueFrom = var.secret_key_arn }
      ]
      healthCheck = {
        command = ["CMD-SHELL", "curl -f http://localhost:8000/health || exit 1"]
        interval = 30
        timeout = 5
        retries = 3
        startPeriod = 60
      }
    }
  ])
}
```

**Features:**
- **Health Checks**: Container-level health monitoring
- **Secrets Management**: Secure credential handling
- **Environment Variables**: Configuration management
- **Resource Limits**: CPU and memory constraints

### **Frontend Task Definition**

```hcl
resource "aws_ecs_task_definition" "frontend" {
  family                   = "ecommerce-production-frontend-task"
  network_mode            = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                     = 512
  memory                  = 1024
  execution_role_arn      = aws_iam_role.ecs_execution_role.arn
  task_role_arn          = aws_iam_role.ecs_task_role.arn

  container_definitions = jsonencode([
    {
      name  = "frontend"
      image = "ghcr.io/your-org/ecommerce/frontend:latest"
      portMappings = [{ containerPort = 3000, protocol = "tcp" }]
      environment = [
        { name = "NODE_ENV", value = "production" },
        { name = "API_URL", value = "http://backend.production.yourdomain.com:8000" }
      ]
      healthCheck = {
        command = ["CMD-SHELL", "curl -f http://localhost:3000/health || exit 1"]
        interval = 30
        timeout = 5
        retries = 3
        startPeriod = 60
      }
    }
  ])
}
```

**Features:**
- **Service Discovery**: Internal API communication
- **Health Checks**: Frontend health monitoring
- **Environment Configuration**: Production settings

## 🔍 Service Discovery

### **Cloud Map Configuration**

```hcl
resource "aws_service_discovery_private_dns_namespace" "main" {
  name        = "production.yourdomain.com"
  description = "Service discovery namespace for production environment"
  vpc         = var.vpc_id
}

resource "aws_service_discovery_service" "backend" {
  name = "backend"
  dns_config {
    namespace_id = aws_service_discovery_private_dns_namespace.main.id
    dns_records {
      ttl  = 10
      type = "A"
    }
    routing_policy = "MULTIVALUE"
  }
}
```

**Features:**
- **Private DNS**: Internal service resolution
- **Multi-value Routing**: Load balancing across instances
- **TTL Configuration**: DNS caching optimization

### **Service Communication**

```bash
# Backend service can reach frontend via:
http://frontend.production.yourdomain.com:3000

# Frontend service can reach backend via:
http://backend.production.yourdomain.com:8000
```

## 📈 Auto Scaling

### **Backend Auto Scaling**

```hcl
resource "aws_appautoscaling_target" "backend" {
  max_capacity       = 20
  min_capacity       = 1
  resource_id        = "service/ecommerce-production-cluster/ecommerce-production-backend-service"
  scalable_dimension = "ecs:service:DesiredCount"
  service_namespace  = "ecs"
}

resource "aws_appautoscaling_policy" "backend_cpu" {
  name               = "ecommerce-production-backend-cpu-scaling"
  policy_type        = "TargetTrackingScaling"
  target_tracking_scaling_policy_configuration {
    predefined_metric_specification {
      predefined_metric_type = "ECSServiceAverageCPUUtilization"
    }
    target_value = 70
  }
}
```

**Features:**
- **CPU-based Scaling**: Scale based on CPU utilization
- **Memory-based Scaling**: Scale based on memory utilization
- **Target Tracking**: Smooth scaling behavior
- **Min/Max Capacity**: Resource limits

### **Frontend Auto Scaling**

```hcl
resource "aws_appautoscaling_target" "frontend" {
  max_capacity       = 10
  min_capacity       = 1
  resource_id        = "service/ecommerce-production-cluster/ecommerce-production-frontend-service"
  scalable_dimension = "ecs:service:DesiredCount"
  service_namespace  = "ecs"
}
```

**Features:**
- **Independent Scaling**: Separate scaling policies
- **Resource Optimization**: Appropriate capacity limits
- **Performance Monitoring**: Real-time scaling decisions

## 🏥 Health Checks

### **Container Health Checks**

```hcl
healthCheck = {
  command = [
    "CMD-SHELL",
    "curl -f http://localhost:8000/health || exit 1"
  ]
  interval    = 30
  timeout     = 5
  retries     = 3
  startPeriod = 60
}
```

**Features:**
- **HTTP Health Checks**: Application-level health monitoring
- **Grace Period**: Initial startup time allowance
- **Retry Logic**: Failure tolerance configuration
- **Timeout Handling**: Response time limits

### **Service Health Checks**

```hcl
resource "aws_service_discovery_service" "backend" {
  health_check_grace_period_seconds = 30
}
```

**Features:**
- **Service Discovery Health**: DNS health monitoring
- **Grace Period**: Service startup time
- **Automatic Removal**: Unhealthy instance removal

## 🔄 Rolling Deployments

### **Deployment Configuration**

```hcl
deployment_configuration {
  maximum_percent         = 200
  minimum_healthy_percent = 50
  
  deployment_circuit_breaker {
    enable   = true
    rollback = true
  }
}
```

**Features:**
- **Blue-Green Deployment**: Zero-downtime deployments
- **Circuit Breaker**: Automatic rollback on failures
- **Health Monitoring**: Deployment health checks
- **Gradual Rollout**: Controlled deployment process

### **Deployment Process**

1. **New Task Definition**: Updated container image
2. **Gradual Replacement**: Old tasks replaced with new ones
3. **Health Verification**: New tasks must pass health checks
4. **Automatic Rollback**: Failed deployments are rolled back
5. **Service Update**: Service updated with new task definition

## 📊 Monitoring and Alerting

### **CloudWatch Alarms**

```hcl
resource "aws_cloudwatch_metric_alarm" "backend_cpu_high" {
  alarm_name          = "ecommerce-production-backend-cpu-high"
  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = "2"
  metric_name         = "CPUUtilization"
  namespace           = "AWS/ECS"
  period              = "300"
  statistic           = "Average"
  threshold           = "80"
  alarm_actions       = var.alarm_actions
}
```

**Features:**
- **CPU Monitoring**: High CPU utilization alerts
- **Memory Monitoring**: High memory utilization alerts
- **Task Count Monitoring**: Service availability alerts
- **Custom Actions**: SNS notifications and auto-scaling

### **Log Management**

```hcl
resource "aws_cloudwatch_log_group" "backend_logs" {
  name              = "/ecs/ecommerce-production-backend-task"
  retention_in_days = 30
}
```

**Features:**
- **Centralized Logging**: All container logs in CloudWatch
- **Log Retention**: Configurable retention periods
- **Log Streaming**: Real-time log access
- **Log Analysis**: CloudWatch Insights queries

## 🔒 Security Configuration

### **IAM Roles**

```hcl
resource "aws_iam_role" "ecs_execution_role" {
  name = "ecommerce-production-ecs-execution-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "ecs-tasks.amazonaws.com"
        }
      }
    ]
  })
}
```

**Features:**
- **Execution Role**: Container startup permissions
- **Task Role**: Application runtime permissions
- **Least Privilege**: Minimal required permissions
- **Secrets Access**: Secure credential retrieval

### **Security Groups**

```hcl
# Backend security group allows traffic from ALB
resource "aws_security_group" "backend" {
  ingress {
    from_port       = 8000
    to_port         = 8000
    protocol        = "tcp"
    security_groups = [var.alb_security_group_id]
  }
}
```

**Features:**
- **Network Isolation**: Private subnet deployment
- **Port Restrictions**: Specific port access only
- **Source Security Groups**: ALB-only access
- **Egress Control**: Outbound traffic management

## 🛠️ Operations

### **Service Management**

```bash
# Update service
aws ecs update-service \
  --cluster ecommerce-production-cluster \
  --service ecommerce-production-backend-service \
  --task-definition ecommerce-production-backend-task:2

# Scale service
aws ecs update-service \
  --cluster ecommerce-production-cluster \
  --service ecommerce-production-backend-service \
  --desired-count 5

# Stop service
aws ecs update-service \
  --cluster ecommerce-production-cluster \
  --service ecommerce-production-backend-service \
  --desired-count 0
```

### **Task Management**

```bash
# List tasks
aws ecs list-tasks \
  --cluster ecommerce-production-cluster \
  --service-name ecommerce-production-backend-service

# Describe task
aws ecs describe-tasks \
  --cluster ecommerce-production-cluster \
  --tasks <task-arn>

# Execute command
aws ecs execute-command \
  --cluster ecommerce-production-cluster \
  --task <task-arn> \
  --container backend \
  --interactive \
  --command "/bin/bash"
```

### **Service Discovery**

```bash
# List services
aws servicediscovery list-services \
  --namespace-id <namespace-id>

# Describe service
aws servicediscovery describe-service \
  --id <service-id>

# List instances
aws servicediscovery list-instances \
  --service-id <service-id>
```

## 🔧 Customization

### **Environment-Specific Configuration**

#### **Development Environment**
```hcl
environment = "dev"
backend_cpu = 512
backend_memory = 1024
backend_desired_count = 1
backend_max_capacity = 3
```

#### **Production Environment**
```hcl
environment = "production"
backend_cpu = 1024
backend_memory = 2048
backend_desired_count = 2
backend_max_capacity = 20
```

### **Adding New Services**

1. **Create Task Definition**:
```hcl
resource "aws_ecs_task_definition" "new_service" {
  family = "ecommerce-production-new-service-task"
  # ... configuration
}
```

2. **Create ECS Service**:
```hcl
resource "aws_ecs_service" "new_service" {
  name = "ecommerce-production-new-service"
  # ... configuration
}
```

3. **Add Service Discovery**:
```hcl
resource "aws_service_discovery_service" "new_service" {
  name = "new-service"
  # ... configuration
}
```

4. **Configure Auto Scaling**:
```hcl
resource "aws_appautoscaling_target" "new_service" {
  # ... configuration
}
```

## 🚨 Troubleshooting

### **Common Issues**

#### **Service Won't Start**
```bash
# Check service events
aws ecs describe-services \
  --cluster ecommerce-production-cluster \
  --services ecommerce-production-backend-service

# Check task definition
aws ecs describe-task-definition \
  --task-definition ecommerce-production-backend-task
```

#### **Health Check Failures**
```bash
# Check container logs
aws logs get-log-events \
  --log-group-name /ecs/ecommerce-production-backend-task \
  --log-stream-name <stream-name>

# Execute command to debug
aws ecs execute-command \
  --cluster ecommerce-production-cluster \
  --task <task-arn> \
  --container backend \
  --interactive \
  --command "/bin/bash"
```

#### **Auto Scaling Issues**
```bash
# Check scaling targets
aws application-autoscaling describe-scalable-targets \
  --service-namespace ecs

# Check scaling policies
aws application-autoscaling describe-scaling-policies \
  --service-namespace ecs
```

### **Debug Commands**

#### **Service Debugging**
```bash
# Check service status
aws ecs describe-services \
  --cluster ecommerce-production-cluster \
  --services ecommerce-production-backend-service

# Check task health
aws ecs describe-tasks \
  --cluster ecommerce-production-cluster \
  --tasks <task-arn>
```

#### **Service Discovery Debugging**
```bash
# Check namespace
aws servicediscovery describe-namespace \
  --id <namespace-id>

# Check service
aws servicediscovery describe-service \
  --id <service-id>
```

## 📚 Additional Resources

### **AWS Documentation**
- [ECS Documentation](https://docs.aws.amazon.com/ecs/)
- [Service Discovery](https://docs.aws.amazon.com/cloud-map/)
- [Auto Scaling](https://docs.aws.amazon.com/autoscaling/)
- [CloudWatch](https://docs.aws.amazon.com/cloudwatch/)

### **Terraform Documentation**
- [ECS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/ecs_cluster)
- [Service Discovery](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/service_discovery_service)
- [Auto Scaling](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/appautoscaling_target)

### **Best Practices**
- [ECS Best Practices](https://docs.aws.amazon.com/ecs/latest/bestpracticesguide/)
- [Service Discovery Best Practices](https://docs.aws.amazon.com/cloud-map/latest/dg/best-practices.html)
- [Auto Scaling Best Practices](https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-benefits.html)

## 📞 Support

For issues related to the ECS configuration:

1. **Check the logs**: Review CloudWatch logs for errors
2. **Validate configuration**: Run `terraform validate`
3. **Check AWS console**: Verify resources in AWS console
4. **Review documentation**: Check AWS and Terraform documentation
5. **Create issue**: Open a GitHub issue with detailed information
