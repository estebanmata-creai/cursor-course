# ☁️ AWS Secrets Configuration Guide

This guide provides detailed instructions for configuring AWS secrets and resources for the E-commerce GitHub Actions workflows.

## 🔧 AWS IAM Configuration

### **1. Create IAM User for GitHub Actions**

#### **Step 1: Create IAM User**
```bash
# Create IAM user for GitHub Actions
aws iam create-user --user-name github-actions-ecommerce

# Create access key
aws iam create-access-key --user-name github-actions-ecommerce
```

#### **Step 2: Configure IAM Policy**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ecs:UpdateService",
        "ecs:DescribeServices",
        "ecs:DescribeTaskDefinition",
        "ecs:RegisterTaskDefinition",
        "ecs:ListServices",
        "ecs:ListTasks",
        "ecs:DescribeTasks",
        "s3:PutObject",
        "s3:DeleteObject",
        "s3:GetObject",
        "s3:ListBucket",
        "s3:PutObjectAcl",
        "cloudfront:CreateInvalidation",
        "cloudfront:GetInvalidation",
        "cloudfront:ListInvalidations",
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents",
        "logs:DescribeLogGroups",
        "logs:DescribeLogStreams"
      ],
      "Resource": [
        "arn:aws:ecs:*:*:service/ecommerce-*",
        "arn:aws:ecs:*:*:task-definition/ecommerce-*",
        "arn:aws:ecs:*:*:cluster/ecommerce-*",
        "arn:aws:s3:::ecommerce-*",
        "arn:aws:cloudfront::*:distribution/*",
        "arn:aws:logs:*:*:log-group:/ecs/ecommerce-*"
      ]
    }
  ]
}
```

### **2. ECS Configuration**

#### **ECS Cluster Setup**
```bash
# Create ECS cluster
aws ecs create-cluster --cluster-name ecommerce-cluster

# Create ECS cluster for staging
aws ecs create-cluster --cluster-name ecommerce-staging-cluster
```

#### **ECS Service Configuration**
```json
{
  "serviceName": "ecommerce-backend-service",
  "cluster": "ecommerce-cluster",
  "taskDefinition": "ecommerce-backend-task",
  "desiredCount": 2,
  "launchType": "FARGATE",
  "networkConfiguration": {
    "awsvpcConfiguration": {
      "subnets": ["subnet-12345678", "subnet-87654321"],
      "securityGroups": ["sg-12345678"],
      "assignPublicIp": "ENABLED"
    }
  },
  "loadBalancers": [
    {
      "targetGroupArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:targetgroup/ecommerce-backend/1234567890123456",
      "containerName": "ecommerce-backend",
      "containerPort": 8000
    }
  ]
}
```

### **3. S3 Configuration**

#### **S3 Bucket Setup**
```bash
# Create S3 buckets
aws s3 mb s3://ecommerce-frontend-staging
aws s3 mb s3://ecommerce-frontend-production

# Configure bucket policies
aws s3api put-bucket-policy --bucket ecommerce-frontend-staging --policy file://s3-policy-staging.json
aws s3api put-bucket-policy --bucket ecommerce-frontend-production --policy file://s3-policy-production.json
```

#### **S3 Bucket Policy (Staging)**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::ecommerce-frontend-staging/*"
    }
  ]
}
```

#### **S3 Bucket Policy (Production)**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::ecommerce-frontend-production/*"
    }
  ]
}
```

### **4. CloudFront Configuration**

#### **CloudFront Distribution Setup**
```json
{
  "CallerReference": "ecommerce-frontend-staging",
  "Comment": "E-commerce Frontend Staging Distribution",
  "DefaultCacheBehavior": {
    "TargetOriginId": "S3-ecommerce-frontend-staging",
    "ViewerProtocolPolicy": "redirect-to-https",
    "AllowedMethods": ["GET", "HEAD"],
    "CachedMethods": ["GET", "HEAD"],
    "Compress": true,
    "CachePolicyId": "4135ea2d-6df8-44a3-9df3-4b5a84be39ad"
  },
  "Origins": {
    "Quantity": 1,
    "Items": [
      {
        "Id": "S3-ecommerce-frontend-staging",
        "DomainName": "ecommerce-frontend-staging.s3.amazonaws.com",
        "S3OriginConfig": {
          "OriginAccessIdentity": "origin-access-identity/cloudfront/E1234567890ABC"
        }
      }
    ]
  },
  "Enabled": true,
  "PriceClass": "PriceClass_100",
  "HttpVersion": "http2",
  "IsIPv6Enabled": true
}
```

## 🔐 AWS Secrets Manager

### **1. Store Secrets in AWS Secrets Manager**

#### **Database Secrets**
```bash
# Store database credentials
aws secretsmanager create-secret \
  --name "ecommerce/database/production" \
  --description "Production database credentials" \
  --secret-string '{
    "username": "ecommerce_user",
    "password": "secure_password_here",
    "host": "prod-db.cluster-xyz.us-east-1.rds.amazonaws.com",
    "port": "5432",
    "database": "ecommerce_prod"
  }'
```

#### **Redis Secrets**
```bash
# Store Redis credentials
aws secretsmanager create-secret \
  --name "ecommerce/redis/production" \
  --description "Production Redis credentials" \
  --secret-string '{
    "password": "redis_secure_password",
    "host": "prod-redis.xyz.cache.amazonaws.com",
    "port": "6379"
  }'
```

#### **Application Secrets**
```bash
# Store application secrets
aws secretsmanager create-secret \
  --name "ecommerce/application/production" \
  --description "Production application secrets" \
  --secret-string '{
    "secret_key": "your-super-secret-key-here",
    "jwt_secret_key": "your-jwt-secret-key-here",
    "encryption_key": "your-encryption-key-here"
  }'
```

### **2. IAM Policy for Secrets Manager**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "secretsmanager:GetSecretValue",
        "secretsmanager:DescribeSecret"
      ],
      "Resource": [
        "arn:aws:secretsmanager:*:*:secret:ecommerce/*"
      ]
    }
  ]
}
```

## 🗄️ RDS Configuration

### **1. RDS Instance Setup**
```bash
# Create RDS instance
aws rds create-db-instance \
  --db-instance-identifier ecommerce-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --engine-version 15.4 \
  --master-username ecommerce_user \
  --master-user-password secure_password_here \
  --allocated-storage 20 \
  --storage-type gp2 \
  --vpc-security-group-ids sg-12345678 \
  --db-subnet-group-name ecommerce-db-subnet-group \
  --backup-retention-period 7 \
  --multi-az \
  --storage-encrypted
```

### **2. RDS Security Group**
```bash
# Create security group for RDS
aws ec2 create-security-group \
  --group-name ecommerce-db-sg \
  --description "Security group for E-commerce database"

# Allow inbound connections from ECS
aws ec2 authorize-security-group-ingress \
  --group-id sg-12345678 \
  --protocol tcp \
  --port 5432 \
  --source-group sg-87654321
```

## 🔴 ElastiCache Configuration

### **1. Redis Cluster Setup**
```bash
# Create Redis cluster
aws elasticache create-cache-cluster \
  --cache-cluster-id ecommerce-redis \
  --cache-node-type cache.t3.micro \
  --engine redis \
  --num-cache-nodes 1 \
  --vpc-security-group-ids sg-12345678 \
  --cache-subnet-group-name ecommerce-redis-subnet-group
```

### **2. Redis Security Group**
```bash
# Create security group for Redis
aws ec2 create-security-group \
  --group-name ecommerce-redis-sg \
  --description "Security group for E-commerce Redis"

# Allow inbound connections from ECS
aws ec2 authorize-security-group-ingress \
  --group-id sg-12345678 \
  --protocol tcp \
  --port 6379 \
  --source-group sg-87654321
```

## 🔒 Security Best Practices

### **1. IAM Best Practices**
- Use least privilege principle
- Rotate access keys regularly
- Use IAM roles when possible
- Enable MFA for sensitive operations
- Monitor access with CloudTrail

### **2. Secrets Management**
- Use AWS Secrets Manager for sensitive data
- Rotate secrets regularly
- Encrypt secrets at rest and in transit
- Use different secrets for different environments
- Monitor secret access

### **3. Network Security**
- Use VPC for network isolation
- Configure security groups properly
- Use private subnets for databases
- Enable VPC Flow Logs
- Use WAF for web application protection

## 📊 Monitoring and Logging

### **1. CloudWatch Configuration**
```bash
# Create log groups
aws logs create-log-group --log-group-name /ecs/ecommerce-backend
aws logs create-log-group --log-group-name /ecs/ecommerce-frontend

# Set retention policy
aws logs put-retention-policy \
  --log-group-name /ecs/ecommerce-backend \
  --retention-in-days 30
```

### **2. CloudWatch Alarms**
```bash
# Create CPU utilization alarm
aws cloudwatch put-metric-alarm \
  --alarm-name "ecommerce-backend-cpu-high" \
  --alarm-description "CPU utilization is high" \
  --metric-name CPUUtilization \
  --namespace AWS/ECS \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 2
```

## 🚨 Troubleshooting

### **Common Issues**

#### **Access Denied Errors**
```bash
# Check IAM permissions
aws iam simulate-principal-policy \
  --policy-source-arn arn:aws:iam::123456789012:user/github-actions-ecommerce \
  --action-names ecs:UpdateService \
  --resource-arns arn:aws:ecs:us-east-1:123456789012:service/ecommerce-cluster/ecommerce-backend-service
```

#### **Secret Access Issues**
```bash
# Test secret access
aws secretsmanager get-secret-value \
  --secret-id ecommerce/database/production
```

#### **ECS Service Issues**
```bash
# Check service status
aws ecs describe-services \
  --cluster ecommerce-cluster \
  --services ecommerce-backend-service
```

## 📚 Additional Resources

### **AWS Documentation**
- [AWS IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/)
- [AWS ECS Documentation](https://docs.aws.amazon.com/ecs/)
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/)
- [AWS CloudFront Documentation](https://docs.aws.amazon.com/cloudfront/)

### **Security Resources**
- [AWS Security Best Practices](https://aws.amazon.com/security/security-resources/)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/)
