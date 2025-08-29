# Probely (Snyk API & Web) Integration Guide for AltoroJ

## Overview
This AltoroJ application is integrated with Probely (now "Snyk API & Web") for comprehensive web application security testing. Probely specializes in dynamic application security testing (DAST) and API security scanning.

## What is Probely?
Probely is now part of Snyk and branded as "Snyk API & Web" (formerly Probely). It provides:
- **Dynamic Application Security Testing (DAST)** - Tests running applications for vulnerabilities
- **API Security Testing** - Specialized scanning for REST APIs and GraphQL endpoints  
- **Web Application Scanning** - Comprehensive security testing for web applications
- **Authenticated Scanning** - Tests applications behind login forms and authentication

## Integration Components

### Configuration Files
- **`WebContent/WEB-INF/lib/probely-config.properties`** - Target configuration and API settings
- **`scripts/create-probely-target.py`** - Python script for target creation via API

### Target Configuration
- **Target Name**: AltoroJ Demo Banking Application
- **Target Type**: Web application (`web`)
- **Target URL**: http://localhost:8080 (configurable)
- **Scan Profile**: Default web application profile

## Setup Instructions

### 1. Get Probely API Token
1. Visit https://app.probely.com (Snyk API & Web dashboard)
2. Navigate to Account Settings → API Tokens
3. Generate a new API token
4. Set environment variable: `export PROBELY_API_TOKEN=your_token_here`

### 2. Create Target
```bash
# Install Python dependencies
pip install requests

# Create target in Probely
python scripts/create-probely-target.py
```

### 3. Configure Authentication (Optional)
For authenticated scanning of protected areas:
1. Log into Probely dashboard
2. Navigate to your AltoroJ target
3. Configure login sequence or form-based authentication
4. Set up logout detection

## API Integration

### Target Creation API
```bash
curl -X POST https://api.probely.com/targets/ \
  -H "Authorization: JWT YOUR_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "site": {
      "url": "http://localhost:8080",
      "name": "AltoroJ Demo Banking Application",
      "description": "Intentionally vulnerable banking application for security testing"
    },
    "scan_profile": "default-web-profile"
  }'
```

### Available Scan Profiles
- **Web Application Profiles**: For testing web applications and SPAs
- **API Profiles**: For testing standalone APIs with OpenAPI/Swagger schemas
- **Custom Profiles**: Tailored scanning configurations

## Scanning Capabilities

### Web Application Testing
- **SQL Injection** - Tests for database injection vulnerabilities
- **Cross-Site Scripting (XSS)** - Identifies XSS vulnerabilities
- **Authentication Bypass** - Tests authentication mechanisms
- **Session Management** - Validates session handling
- **Input Validation** - Tests form inputs and parameters

### API Security Testing
- **REST API Scanning** - Tests REST endpoints for security issues
- **GraphQL Testing** - Specialized GraphQL vulnerability detection
- **Authentication Testing** - API authentication and authorization flaws
- **Input Validation** - API parameter and payload testing

## Integration with Existing Snyk Setup

This Probely integration complements the existing Snyk dependency and code scanning:

### Snyk (Dependency/Code Scanning)
- **Static Analysis**: Scans source code and dependencies
- **Vulnerability Database**: Known CVEs and security advisories
- **CI/CD Integration**: Automated scanning in build pipeline
- **License Compliance**: Open source license checking

### Probely (Web Application Scanning)  
- **Dynamic Analysis**: Tests running application behavior
- **Runtime Vulnerabilities**: Issues only visible when application is running
- **Authentication Testing**: Tests login flows and session management
- **Business Logic Flaws**: Application-specific security issues

## Monitoring & Reporting

### Probely Dashboard
Access real-time scan results and vulnerability reports at:
https://app.probely.com

### API Access
Programmatic access to scan results and target management using Probely REST API with JWT authentication.

## Intentional Vulnerabilities

AltoroJ contains intentional security vulnerabilities perfect for Probely testing:
- **SQL Injection** in login forms and transaction queries
- **Cross-Site Scripting** in feedback forms and search functionality
- **Authentication Bypass** in admin functions
- **Command Injection** in file processing features
- **Session Management Issues** in user authentication

These vulnerabilities provide excellent test cases for validating Probely's scanning capabilities.
