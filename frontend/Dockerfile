# =============================================================================
# Multi-stage Dockerfile for E-commerce Frontend (React + Vite + TypeScript)
# =============================================================================
# Features:
# - Node.js 18 Alpine for build stage
# - Nginx Alpine for production stage
# - pnpm for fast package management
# - Asset optimization and compression
# - Security headers and hardening
# - Non-root user for security
# =============================================================================

# =============================================================================
# Stage 1: Base Image with Node.js 18 and pnpm
# =============================================================================
FROM node:18-alpine as base

# Install pnpm globally
RUN npm install -g pnpm@8.15.0

# Set working directory
WORKDIR /app

# Copy package files for dependency installation
COPY package.json pnpm-lock.yaml* ./

# =============================================================================
# Stage 2: Dependencies Installation
# =============================================================================
FROM base as dependencies

# Install dependencies (handle missing lockfile gracefully)
RUN pnpm install --no-frozen-lockfile

# =============================================================================
# Stage 3: Development Environment
# =============================================================================
FROM dependencies as development

# Copy source code
COPY . .

# Create non-root user for security
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nextjs -u 1001

# Change ownership to non-root user
RUN chown -R nextjs:nodejs /app

# Switch to non-root user
USER nextjs

# Expose port
EXPOSE 3000

# Health check for development
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD wget --no-verbose --tries=1 --spider http://localhost:3000 || exit 1

# Development command with hot reload
CMD ["pnpm", "dev", "--host", "0.0.0.0"]

# =============================================================================
# Stage 4: Build Stage
# =============================================================================
FROM dependencies as builder

# Copy source code
COPY . .

# Set build environment variables
ENV NODE_ENV=production
ENV VITE_API_URL=http://localhost:8000

# Build the application
RUN pnpm run build

# =============================================================================
# Stage 5: Production Dependencies
# =============================================================================
FROM node:18-alpine as production-deps

# Install pnpm
RUN npm install -g pnpm@8.15.0

WORKDIR /app

# Copy package files
COPY package.json pnpm-lock.yaml* ./

# Install only production dependencies
RUN pnpm install --no-frozen-lockfile --prod

# =============================================================================
# Stage 6: Production with Nginx
# =============================================================================
FROM nginx:1.25-alpine as production

# Install additional tools for security and optimization
RUN apk add --no-cache \
    curl \
    wget \
    && rm -rf /var/cache/apk/*

# Use existing nginx user (already exists in nginx:alpine image)
# No need to create nginx user/group as they already exist

# Copy built application from builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf
COPY nginx-security.conf /etc/nginx/conf.d/security.conf

# Create nginx directories and set permissions
RUN mkdir -p /var/cache/nginx /var/log/nginx /var/run/nginx && \
    chown -R nginx:nginx /var/cache/nginx /var/log/nginx /var/run/nginx /usr/share/nginx/html && \
    chmod -R 755 /usr/share/nginx/html

# Switch to non-root user
USER nginx

# Expose port
EXPOSE 80

# Health check for production
HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD curl -f http://localhost/health || exit 1

# Start nginx
CMD ["nginx", "-g", "daemon off;"]

# =============================================================================
# Stage 7: Testing Environment
# =============================================================================
FROM dependencies as testing

# Copy source code
COPY . .

# Create non-root user
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nextjs -u 1001

# Change ownership
RUN chown -R nextjs:nodejs /app

# Switch to non-root user
USER nextjs

# Run tests
CMD ["pnpm", "test"]

# =============================================================================
# Build Arguments and Labels
# =============================================================================
ARG BUILD_DATE
ARG VERSION=1.0.0
ARG VCS_REF

LABEL maintainer="E-commerce Team" \
      version=$VERSION \
      description="E-commerce Frontend with React, Vite, and TypeScript" \
      org.label-schema.build-date=$BUILD_DATE \
      org.label-schema.version=$VERSION \
      org.label-schema.vcs-ref=$VCS_REF \
      org.label-schema.schema-version="1.0"
