-- =============================================================================
-- Database Initialization Script for E-commerce Application
-- =============================================================================
-- This script initializes the database with necessary extensions and configurations
-- =============================================================================

-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Create database for testing
CREATE DATABASE ecommerce_test;

-- Create test database user
CREATE USER ecommerce_test_user WITH PASSWORD 'ecommerce_test_password';
GRANT ALL PRIVILEGES ON DATABASE ecommerce_test TO ecommerce_test_user;

-- Set timezone
SET timezone = 'UTC';

-- Use public schema (default)
-- No custom schema needed for this application
