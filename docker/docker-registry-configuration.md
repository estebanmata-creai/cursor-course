# 🐳 Docker Registry Configuration Guide

This guide provides detailed instructions for configuring Docker registry tokens and authentication for the E-commerce GitHub Actions workflows.

## 🔧 Docker Registry Setup

### **1. GitHub Container Registry (GHCR)**

#### **Enable GHCR for Repository**
```bash
# Enable GHCR for the repository
gh api repos/:owner/:repo/packages --method POST \
  --field package_type=container \
  --field name=ecommerce-backend

gh api repos/:owner/:repo/packages --method POST \
  --field package_type=container \
  --field name=ecommerce-frontend
```

#### **Configure Package Permissions**
```bash
# Set package visibility to public
gh api packages/container/ecommerce-backend --method PATCH \
  --field visibility=public

gh api packages/container/ecommerce-frontend --method PATCH \
  --field visibility=public
```

#### **Generate Personal Access Token**
```bash
# Create personal access token for GHCR
gh auth token --scopes write:packages,read:packages,delete:packages
```

### **2. Docker Hub Configuration (Optional)**

#### **Create Docker Hub Account**
1. Go to [Docker Hub](https://hub.docker.com/)
2. Create account or sign in
3. Create organization for the project
4. Generate access token

#### **Docker Hub Access Token**
```bash
# Create Docker Hub access token
# Go to Docker Hub → Account Settings → Security → New Access Token
# Token name: github-actions-ecommerce
# Permissions: Read, Write, Delete
```

### **3. AWS ECR Configuration (Optional)**

#### **Create ECR Repository**
```bash
# Create ECR repositories
aws ecr create-repository --repository-name ecommerce-backend
aws ecr create-repository --repository-name ecommerce-frontend

# Get login token
aws ecr get-login-password --region us-east-1
```

#### **ECR Repository Policy**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowPushPull",
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::123456789012:user/github-actions-ecommerce"
      },
      "Action": [
        "ecr:GetDownloadUrlForLayer",
        "ecr:BatchGetImage",
        "ecr:BatchCheckLayerAvailability",
        "ecr:PutImage",
        "ecr:InitiateLayerUpload",
        "ecr:UploadLayerPart",
        "ecr:CompleteLayerUpload"
      ]
    }
  ]
}
```

## 🔐 Authentication Configuration

### **1. GitHub Actions Authentication**

#### **Automatic Token (Recommended)**
```yaml
# Use GITHUB_TOKEN (automatically provided)
- name: Log in to Container Registry
  uses: docker/login-action@v3
  with:
    registry: ghcr.io
    username: ${{ github.actor }}
    password: ${{ secrets.GITHUB_TOKEN }}
```

#### **Personal Access Token**
```yaml
# Use personal access token
- name: Log in to Container Registry
  uses: docker/login-action@v3
  with:
    registry: ghcr.io
    username: ${{ github.actor }}
    password: ${{ secrets.GHCR_TOKEN }}
```

### **2. Docker Hub Authentication**

#### **Docker Hub Login**
```yaml
- name: Log in to Docker Hub
  uses: docker/login-action@v3
  with:
    username: ${{ secrets.DOCKERHUB_USERNAME }}
    password: ${{ secrets.DOCKERHUB_TOKEN }}
```

### **3. AWS ECR Authentication**

#### **ECR Login**
```yaml
- name: Log in to Amazon ECR
  id: login-ecr
  uses: aws-actions/amazon-ecr-login@v2
  with:
    region: ${{ env.AWS_REGION }}

- name: Build and push to ECR
  run: |
    docker build -t $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG .
    docker push $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG
  env:
    ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
    ECR_REPOSITORY: ecommerce-backend
    IMAGE_TAG: ${{ github.sha }}
```

## 🏷️ Image Tagging Strategy

### **1. Tag Naming Convention**

#### **Semantic Versioning**
```yaml
# Production tags
latest
v1.0.0
v1.0.0-stable

# Staging tags
staging
v1.0.0-staging
develop

# Feature tags
feature/user-authentication
feature/payment-integration

# Pull request tags
pr-123
pr-456
```

#### **Environment-based Tags**
```yaml
# Environment tags
production
staging
development

# Branch-based tags
main
develop
feature/user-auth
```

### **2. Multi-platform Builds**

#### **Platform Support**
```yaml
# Supported platforms
platforms: linux/amd64,linux/arm64

# Build for specific platforms
platforms: linux/amd64  # Intel/AMD 64-bit
platforms: linux/arm64  # ARM 64-bit
platforms: linux/arm/v7 # ARM 32-bit
```

## 🔒 Security Configuration

### **1. Image Security Scanning**

#### **Trivy Security Scan**
```yaml
- name: Run Trivy vulnerability scanner
  uses: aquasecurity/trivy-action@master
  with:
    image-ref: 'ghcr.io/${{ github.repository }}/backend:${{ github.sha }}'
    format: 'sarif'
    output: 'trivy-results.sarif'

- name: Upload Trivy scan results
  uses: github/codeql-action/upload-sarif@v2
  with:
    sarif_file: 'trivy-results.sarif'
```

#### **Snyk Security Scan**
```yaml
- name: Run Snyk to check for vulnerabilities
  uses: snyk/actions/docker@master
  env:
    SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
  with:
    image: ghcr.io/${{ github.repository }}/backend:${{ github.sha }}
    args: --severity-threshold=high
```

### **2. Image Signing**

#### **Cosign Image Signing**
```yaml
- name: Sign image with Cosign
  uses: sigstore/cosign-installer@v2
  with:
    cosign-release: 'v2.0.0'

- name: Sign the image
  run: |
    cosign sign --yes ghcr.io/${{ github.repository }}/backend:${{ github.sha }}
  env:
    COSIGN_EXPERIMENTAL: 1
```

## 📊 Registry Monitoring

### **1. Image Usage Tracking**

#### **Registry Analytics**
```bash
# View package downloads
gh api packages/container/ecommerce-backend/stats

# View package versions
gh api packages/container/ecommerce-backend/versions
```

#### **Storage Usage**
```bash
# Check registry storage usage
gh api packages/container/ecommerce-backend
```

### **2. Cleanup Policies**

#### **Automatic Cleanup**
```yaml
# Cleanup old images
- name: Cleanup old images
  run: |
    # Delete images older than 30 days
    gh api packages/container/ecommerce-backend/versions \
      --jq '.[] | select(.created_at < (now - 30*24*60*60 | strftime("%Y-%m-%dT%H:%M:%SZ"))) | .id' \
      | xargs -I {} gh api packages/container/ecommerce-backend/versions/{} --method DELETE
```

## 🚨 Troubleshooting

### **Common Issues**

#### **Authentication Failures**
```bash
# Test authentication
docker login ghcr.io -u $GITHUB_ACTOR -p $GITHUB_TOKEN

# Check token permissions
gh auth status
```

#### **Push Failures**
```bash
# Check repository permissions
gh api packages/container/ecommerce-backend

# Verify package exists
gh api packages/container/ecommerce-backend/versions
```

#### **Pull Failures**
```bash
# Test image pull
docker pull ghcr.io/owner/repo/backend:latest

# Check image tags
gh api packages/container/ecommerce-backend/versions
```

### **Debug Commands**

#### **Registry Debugging**
```bash
# List all packages
gh api packages/container

# Check package details
gh api packages/container/ecommerce-backend

# View package versions
gh api packages/container/ecommerce-backend/versions
```

#### **Docker Debugging**
```bash
# Check Docker daemon
docker info

# List local images
docker images

# Check image layers
docker history ghcr.io/owner/repo/backend:latest
```

## 📚 Additional Resources

### **GitHub Container Registry**
- [GHCR Documentation](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)
- [GHCR Authentication](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-to-the-container-registry)
- [GHCR Permissions](https://docs.github.com/en/packages/learn-github-packages/about-permissions-for-github-packages)

### **Docker Hub**
- [Docker Hub Documentation](https://docs.docker.com/docker-hub/)
- [Docker Hub Access Tokens](https://docs.docker.com/docker-hub/access-tokens/)
- [Docker Hub Organizations](https://docs.docker.com/docker-hub/organizations/)

### **AWS ECR**
- [ECR Documentation](https://docs.aws.amazon.com/ecr/)
- [ECR Authentication](https://docs.aws.amazon.com/ecr/latest/userguide/registry_auth.html)
- [ECR Repository Policies](https://docs.aws.amazon.com/ecr/latest/userguide/repository-policies.html)

### **Security**
- [Container Security Best Practices](https://docs.docker.com/engine/security/)
- [Image Security Scanning](https://docs.docker.com/docker-hub/vulnerability-scanning/)
- [Image Signing](https://docs.sigstore.dev/cosign/overview/)
