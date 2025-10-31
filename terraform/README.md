# 🏗️ E-commerce AWS Infrastructure with Terraform

This repository contains a comprehensive Terraform configuration for deploying a complete e-commerce infrastructure on AWS, including VPC, ECS Fargate, RDS PostgreSQL, ElastiCache Redis, Application Load Balancer, and auto-scaling capabilities.

## 📋 Infrastructure Overview

### **🏗️ Architecture Components**

- **VPC**: Custom VPC with public and private subnets across multiple AZs
- **ECS Fargate**: Container orchestration with auto-scaling
- **RDS PostgreSQL**: Managed database with Multi-AZ support
- **ElastiCache Redis**: In-memory caching layer
- **Application Load Balancer**: Traffic distribution and SSL termination
- **Security Groups**: Optimized security rules for all components
- **CloudWatch**: Comprehensive monitoring and logging
- **Auto Scaling**: CPU and memory-based scaling policies

### **🔒 Security Features**

- **Network Isolation**: Private subnets for databases and application servers
- **Security Groups**: Least privilege access rules
- **Encryption**: Data encryption at rest and in transit
- **VPC Flow Logs**: Network traffic monitoring
- **CloudWatch Alarms**: Proactive monitoring and alerting

## 🚀 Quick Start

### **Prerequisites**

1. **AWS CLI** configured with appropriate credentials
2. **Terraform** >= 1.0 installed
3. **AWS Account** with necessary permissions
4. **Domain name** (optional, for SSL certificates)

### **1. Clone and Setup**

```bash
# Clone the repository
git clone <repository-url>
cd terraform

# Copy and customize variables
cp terraform.tfvars.example terraform.tfvars
```

### **2. Configure Variables**

Edit `terraform.tfvars` with your specific values:

```hcl
# Basic Configuration
project_name = "ecommerce"
environment  = "production"
aws_region   = "us-east-1"
owner        = "Your Team"

# Domain Configuration (optional)
domain_name = "yourdomain.com"
ssl_certificate_arn = "arn:aws:acm:us-east-1:123456789012:certificate/your-cert"

# Container Configuration
container_image = "ghcr.io/your-org/ecommerce/backend:latest"
```

### **3. Deploy Infrastructure**

```bash
# Initialize Terraform
terraform init

# Plan the deployment
terraform plan

# Apply the configuration
terraform apply
```

### **4. Access Your Application**

After deployment, you'll get the application URL:

```bash
# Get the application URL
terraform output application_url

# Get database connection details
terraform output database_url
```

## 📁 Project Structure

```
terraform/
├── main.tf                 # Main Terraform configuration
├── variables.tf            # Variable definitions
├── outputs.tf             # Output definitions
├── terraform.tfvars.example # Example variables file
├── modules/               # Reusable modules
│   ├── vpc/              # VPC module
│   ├── security-groups/  # Security groups module
│   ├── rds/              # RDS module
│   ├── redis/            # Redis module
│   ├── ecs/              # ECS module
│   └── alb/              # ALB module
└── README.md             # This file
```

## 🔧 Configuration Details

### **VPC Configuration**

```hcl
# VPC with public and private subnets
vpc_cidr = "10.0.0.0/16"

# Public subnets for ALB
public_subnet_cidrs = [
  "10.0.1.0/24",
  "10.0.2.0/24", 
  "10.0.3.0/24"
]

# Private subnets for ECS and databases
private_subnet_cidrs = [
  "10.0.11.0/24",
  "10.0.12.0/24",
  "10.0.13.0/24"
]
```

### **ECS Fargate Configuration**

```hcl
# ECS Task Configuration
ecs_task_cpu    = 1024
ecs_task_memory = 2048

# Auto Scaling Configuration
ecs_min_capacity = 1
ecs_max_capacity = 10
ecs_target_cpu_utilization = 70
ecs_target_memory_utilization = 80
```

### **Database Configuration**

```hcl
# RDS PostgreSQL
rds_instance_class = "db.t3.micro"
rds_allocated_storage = 20
rds_multi_az = false

# Redis Cache
redis_node_type = "cache.t3.micro"
redis_num_cache_nodes = 1
```

## 🛠️ Modules

### **VPC Module**
- Custom VPC with public/private subnets
- Internet Gateway and NAT Gateways
- Route tables and associations
- VPC Flow Logs

### **Security Groups Module**
- ALB security group (HTTP/HTTPS)
- ECS security group (application ports)
- RDS security group (database access)
- Redis security group (cache access)

### **RDS Module**
- PostgreSQL database with encryption
- Automated backups and monitoring
- Parameter groups and option groups
- CloudWatch alarms

### **Redis Module**
- ElastiCache Redis cluster
- Encryption at rest and in transit
- Automated snapshots
- Performance monitoring

### **ECS Module**
- Fargate cluster with container insights
- Task definitions with health checks
- Auto scaling policies
- CloudWatch logging

### **ALB Module**
- Application Load Balancer
- Target groups with health checks
- HTTP to HTTPS redirect
- SSL certificate support

## 🔒 Security Best Practices

### **Network Security**
- Private subnets for databases and application servers
- Public subnets only for load balancers
- Security groups with least privilege access
- VPC Flow Logs for network monitoring

### **Data Security**
- Database encryption at rest
- Redis encryption in transit
- Secure password generation
- Secrets management

### **Monitoring Security**
- CloudWatch alarms for security events
- Log aggregation and analysis
- Automated incident response
- Compliance monitoring

## 📊 Monitoring and Alerting

### **CloudWatch Metrics**
- ECS service metrics (CPU, memory, task count)
- RDS database metrics (CPU, connections, storage)
- ALB metrics (request count, response time, errors)
- Redis metrics (CPU, memory, evictions)

### **CloudWatch Alarms**
- High CPU utilization
- High memory utilization
- Database connection issues
- Load balancer errors
- Service health checks

### **Log Groups**
- ECS container logs
- RDS database logs
- VPC flow logs
- Application logs

## 🚀 Deployment Strategies

### **Blue-Green Deployment**
```bash
# Update container image
terraform apply -var="container_image=ghcr.io/your-org/ecommerce/backend:v2.0.0"

# ECS will automatically deploy the new version
```

### **Rolling Updates**
```bash
# Update task definition
terraform apply -var="ecs_task_cpu=2048" -var="ecs_task_memory=4096"
```

### **Database Updates**
```bash
# Update database instance class
terraform apply -var="rds_instance_class=db.t3.small"
```

## 🔧 Customization

### **Environment-Specific Configurations**

#### **Development Environment**
```hcl
environment = "dev"
rds_instance_class = "db.t3.micro"
ecs_min_capacity = 1
ecs_max_capacity = 3
```

#### **Production Environment**
```hcl
environment = "production"
rds_instance_class = "db.t3.medium"
rds_multi_az = true
ecs_min_capacity = 2
ecs_max_capacity = 20
```

### **Adding New Services**

1. **Create new module** in `modules/` directory
2. **Add module call** in `main.tf`
3. **Update variables** in `variables.tf`
4. **Add outputs** in `outputs.tf`

### **Custom Security Groups**

```hcl
# Add custom security group
resource "aws_security_group" "custom" {
  name_prefix = "${var.name_prefix}-custom-"
  vpc_id      = module.vpc.vpc_id
  
  ingress {
    from_port   = 8080
    to_port     = 8080
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/16"]
  }
}
```

## 🚨 Troubleshooting

### **Common Issues**

#### **Terraform State Issues**
```bash
# Refresh state
terraform refresh

# Import existing resources
terraform import aws_instance.example i-1234567890abcdef0
```

#### **ECS Service Issues**
```bash
# Check ECS service status
aws ecs describe-services --cluster ecommerce-production-cluster --services ecommerce-production-service

# Check task definition
aws ecs describe-task-definition --task-definition ecommerce-production-task
```

#### **Database Connection Issues**
```bash
# Check RDS instance status
aws rds describe-db-instances --db-instance-identifier ecommerce-production-db

# Check security groups
aws ec2 describe-security-groups --group-ids sg-12345678
```

#### **Load Balancer Issues**
```bash
# Check ALB status
aws elbv2 describe-load-balancers --names ecommerce-production-alb

# Check target group health
aws elbv2 describe-target-health --target-group-arn arn:aws:elasticloadbalancing:...
```

### **Debug Commands**

#### **Terraform Debug**
```bash
# Enable debug logging
export TF_LOG=DEBUG
terraform apply

# Check Terraform state
terraform state list
terraform state show aws_ecs_cluster.main
```

#### **AWS CLI Debug**
```bash
# Check AWS credentials
aws sts get-caller-identity

# Check AWS region
aws configure get region
```

## 📈 Cost Optimization

### **Resource Sizing**
- Use appropriate instance sizes
- Enable auto-scaling for cost efficiency
- Use spot instances for non-critical workloads
- Implement resource tagging for cost tracking

### **Storage Optimization**
- Use GP2 storage for databases
- Implement lifecycle policies for logs
- Use S3 for static assets
- Enable compression for logs

### **Network Optimization**
- Use NAT Gateway for private subnets
- Implement VPC endpoints for AWS services
- Use CloudFront for global content delivery
- Optimize security group rules

## 🔄 Maintenance

### **Regular Updates**
- Update Terraform and provider versions
- Apply security patches
- Update container images
- Review and update security groups

### **Backup and Recovery**
- Database automated backups
- Redis snapshots
- Terraform state backup
- Configuration versioning

### **Monitoring and Alerting**
- Review CloudWatch metrics
- Update alarm thresholds
- Test incident response procedures
- Update documentation

## 📚 Additional Resources

### **Terraform Documentation**
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [Terraform Modules](https://registry.terraform.io/browse/modules)
- [Terraform Best Practices](https://www.terraform.io/docs/cloud/guides/recommended-practices/index.html)

### **AWS Documentation**
- [ECS Documentation](https://docs.aws.amazon.com/ecs/)
- [RDS Documentation](https://docs.aws.amazon.com/rds/)
- [ElastiCache Documentation](https://docs.aws.amazon.com/elasticache/)
- [Application Load Balancer Documentation](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/)

### **Security Resources**
- [AWS Security Best Practices](https://aws.amazon.com/security/security-resources/)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/)

## 📞 Support

For issues related to the Terraform configuration:

1. **Check the logs**: Review Terraform and AWS CloudWatch logs
2. **Validate configuration**: Run `terraform validate`
3. **Check state**: Run `terraform state list`
4. **Review documentation**: Check AWS and Terraform documentation
5. **Create issue**: Open a GitHub issue with detailed information

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test the configuration
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
