# Snyk Integration Guide for AltoroJ

## Overview
This AltoroJ application is fully integrated with Snyk for comprehensive security monitoring via API and Web dashboard.

## Components

### Runtime Agent
- **Java Agent**: `snyk-java-runtime-agent.jar` loaded via `JavaAgentListener`
- **Configuration**: `WebContent/WEB-INF/lib/snyk-agent.properties`
- **Project ID**: `d97beb8f-413b-4428-80a0-46fda70b37af`

### Scanning & Monitoring
- **SCA Scanning**: Dependency vulnerability analysis (12 issues found)
- **Code Scanning**: Static analysis for security issues (65 issues found)
- **SARIF Reports**: Available in `src/com/ibm/security/appscan/altoromutual/servlet/`
- **Web Dashboard**: https://app.snyk.io/org/jack.ryan-BF8oF4wTJHiexMNe8DzVof

### API Access
- **Organization**: `jack.ryan-BF8oF4wTJHiexMNe8DzVof`
- **Project Name**: `patch-mutual`
- **REST API**: Integrated with existing Swagger documentation

## Usage

### Local Scanning
```bash
# SCA scan for dependencies
snyk test --all-projects

# Code scan for security issues  
snyk code test

# Monitor project (send results to dashboard)
snyk monitor --all-projects
```

### API Integration
The application's REST API endpoints are documented in Swagger and can be scanned programmatically using Snyk API.

### Intentional Vulnerabilities
This is a demo application with intentional security vulnerabilities:
- Log4j deserialization issues (Critical/High severity)
- SQL injection vulnerabilities
- Cross-site scripting (XSS) issues
- Command injection vulnerabilities

These are configured in `.snyk` policy file with expiration dates for demo purposes.

## Vulnerability Summary

### Dependencies (SCA Scan Results)
- **Total Issues**: 12 vulnerabilities across 27 dependencies
- **Critical**: Log4j deserialization vulnerabilities
- **High**: XML Entity Expansion, SQL Injection, Deserialization issues
- **Medium**: LDAP Injection, Security Bypass, Arbitrary Code Execution
- **Low**: Information Exposure, Man-in-the-Middle

### Code Issues (Static Analysis Results)
- **Total Issues**: 65 security vulnerabilities
- **High Severity**: 24 issues (Command Injection, SQL Injection, XSS)
- **Medium Severity**: 38 issues (XSS, Open Redirect, XXE, Timing Attacks)
- **Low Severity**: 3 issues

### Key Vulnerable Components
1. **Log4j 1.2.16**: Multiple critical deserialization vulnerabilities
2. **Apache Derby 10.8.2.2**: LDAP injection and security bypass
3. **Jersey 2.27**: XML Entity Expansion vulnerability
4. **Commons Lang 2.5**: Uncontrolled recursion
5. **Commons Codec 1.6**: Information exposure

## Configuration Files

### .snyk Policy
Project-level configuration with ignore rules for intentional demo vulnerabilities.

### snyk-agent.properties
Runtime agent configuration with project ID and organization settings.

### Gradle Integration
Snyk plugin configured in `build.gradle` for automated scanning during builds.

## GitHub Actions Setup

### Required Secret Configuration
To enable automated Snyk scanning in GitHub Actions, configure the `SNYK_TOKEN` secret:

1. Go to your repository Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Name: `SNYK_TOKEN`
4. Value: Your Snyk API token (get from https://app.snyk.io/account)
5. Click "Add secret"

### Without SNYK_TOKEN
If `SNYK_TOKEN` is not configured, the GitHub Actions workflow will skip Snyk CLI scanning but continue to pass. The Snyk integration will still work via the web dashboard and other authentication methods.

### Manual Token Generation
1. Visit https://app.snyk.io/account
2. Go to "General Account Settings"
3. Click "Auth Token" section
4. Generate a new token or copy existing token
5. Add as `SNYK_TOKEN` secret in GitHub repository settings

## Monitoring & Reporting

### Web Dashboard
Access real-time vulnerability reports and project status at:
https://app.snyk.io/org/jack.ryan-BF8oF4wTJHiexMNe8DzVof

### API Access
Programmatic access to scan results and project data using Snyk REST API with organization `jack.ryan-BF8oF4wTJHiexMNe8DzVof`.

### CI/CD Integration
GitHub Actions workflow configured for automated security scanning on push and pull requests.
