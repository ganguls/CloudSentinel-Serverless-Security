# CloudSentinel: Enterprise Serverless API Security Framework

CloudSentinel is a production-grade serverless architecture demonstrating enterprise-class cloud-native security engineering. This project implements a comprehensive security framework for AWS serverless environments, providing defense-in-depth against sophisticated web and API threats.

## 🛡️ Security Architecture Layers

-   **JWT Identity & Access Management**: Standards-based authentication and authorization using JSON Web Tokens.
-   **Integrated Security Middleware**: Decoupled security logic for consistent enforcement across all endpoints.
-   **Threat Detection Engine (WAF Logic)**: Inline inspection of request payloads for SQL injection, Cross-Site Scripting (XSS), and malformed data.
-   **Adaptive Rate Limiting**: Per-IP request throttling to prevent resource exhaustion and brute-force attacks.
-   **Audit & Compliance Logging**: Structured, high-fidelity logging for SIEM ingestion and forensic analysis.

## 🏗️ Technical Specification

-   **Gateway**: AWS API Gateway (RestApi)
-   **Compute**: AWS Lambda (Python 3.11+)
-   **Persistence**: Amazon DynamoDB
-   **Identity**: JWT (HS256/RS256)

## 📁 Repository Structure

-   `lambda/auth_service`: Identity and token issuance service.
-   `lambda/api_service`: Core application logic with integrated `security_middleware.py`.
-   `infrastructure/`: CloudFormation/SAM templates and deployment specifications.
-   `dashboard/`: Professional React-based monitoring and audit interface.

## 🚀 Deployment & Local Development

### Backend Configuration
1. Install requirements: `pip install -r requirements.txt`
2. Security policies are centrally defined in `lambda/api_service/middleware.py`.

### Security Dashboard
1. Navigate to `dashboard/`.
2. Execute `npm install` followed by `npm run dev`.
3. Monitor system telemetry and security events.

---
**Disclaimer**: This framework is intended for security engineering demonstration. For production workloads, integration with managed services like AWS WAF, AWS Shield, and AWS KMS is recommended.
