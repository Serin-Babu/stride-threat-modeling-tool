FINDING_RULES = [
    # =========================
    # Authentication Findings
    # =========================
    {
        "question_id": "mfa_enabled",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Spoofing",
        "severity": "High",
        "vulnerability": "MFA is disabled",
        "threat_statement": "Attackers may impersonate legitimate users because multi-factor authentication is not enabled.",
        "recommendation": "Enable MFA for all user accounts."
    },
    {
        "question_id": "auth_passwords_hashed_salted",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Passwords are not salted and hashed",
        "threat_statement": "If passwords are stored insecurely, attackers may recover user credentials after a database breach.",
        "recommendation": "Store passwords using strong salted hashing algorithms such as bcrypt, Argon2, or PBKDF2."
    },
    {
        "question_id": "password_complexity",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Spoofing",
        "severity": "Medium",
        "vulnerability": "Password complexity is not enforced",
        "threat_statement": "Weak passwords may allow attackers to guess or brute-force user accounts.",
        "recommendation": "Enforce a strong password policy with minimum length and complexity requirements."
    },
    {
        "question_id": "login_rate_limiting",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Spoofing",
        "severity": "Medium",
        "vulnerability": "Login rate limiting is disabled",
        "threat_statement": "Attackers may perform brute-force login attempts without being slowed down or blocked.",
        "recommendation": "Enable login rate limiting or temporary lockout after repeated failed login attempts."
    },
    {
        "question_id": "jwt_validation",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "JWT tokens are not properly signed or validated",
        "threat_statement": "Attackers may forge or modify tokens to gain unauthorized privileges.",
        "recommendation": "Use strong signing algorithms and validate token signatures, expiration, issuer, and audience."
    },
    {
        "question_id": "otp_length_secure",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Spoofing",
        "severity": "Medium",
        "vulnerability": "OTP length is weak",
        "threat_statement": "Short OTP codes may be easier for attackers to guess or brute force.",
        "recommendation": "Use OTP codes with at least 6 digits."
    },
    {
        "question_id": "otp_expiry",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Spoofing",
        "severity": "Medium",
        "vulnerability": "OTP does not expire",
        "threat_statement": "Non-expiring OTP codes may be reused by attackers if exposed.",
        "recommendation": "Set short expiration times for OTP codes."
    },
    {
        "question_id": "reset_link_expiry",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Spoofing",
        "severity": "High",
        "vulnerability": "Password reset link does not expire",
        "threat_statement": "Attackers may reuse old reset links to take over user accounts.",
        "recommendation": "Ensure reset links expire after a short time."
    },
    {
        "question_id": "reset_link_single_use",
        "trigger_values": ["no"],
        "component": "authentication",
        "stride": "Spoofing",
        "severity": "Medium",
        "vulnerability": "Password reset link is not single-use",
        "threat_statement": "Reusable reset links may allow repeated unauthorized account reset attempts.",
        "recommendation": "Make password reset links single-use."
    },

    # =========================
    # Backend Findings
    # =========================
    {
        "question_id": "input_validation",
        "trigger_values": ["no"],
        "component": "backend",
        "stride": "Tampering",
        "severity": "High",
        "vulnerability": "Input validation is missing",
        "threat_statement": "Attackers may submit malicious input that changes application behavior or data.",
        "recommendation": "Validate and sanitize all user input on the server side."
    },
    {
        "question_id": "parameterized_queries",
        "trigger_values": ["no"],
        "component": "backend",
        "stride": "Tampering",
        "severity": "High",
        "vulnerability": "Database queries are not parameterized",
        "threat_statement": "The application may be vulnerable to SQL injection attacks.",
        "recommendation": "Use parameterized queries or prepared statements."
    },
    {
        "question_id": "safe_errors",
        "trigger_values": ["no"],
        "component": "backend",
        "stride": "Information Disclosure",
        "severity": "Medium",
        "vulnerability": "Detailed error messages are exposed",
        "threat_statement": "Error messages may expose stack traces, file paths, or framework details to attackers.",
        "recommendation": "Show generic error messages to users and log detailed errors securely on the server."
    },
    {
        "question_id": "api_rate_limiting",
        "trigger_values": ["no"],
        "component": "backend",
        "stride": "Denial of Service",
        "severity": "Medium",
        "vulnerability": "API rate limiting is disabled",
        "threat_statement": "Attackers may overload API endpoints by sending excessive requests.",
        "recommendation": "Enable rate limiting for public and sensitive API endpoints."
    },
    {
        "question_id": "api_authorization",
        "trigger_values": ["no"],
        "component": "backend",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "Authorization checks are missing on protected API endpoints",
        "threat_statement": "Users may access protected API functionality without proper permission checks.",
        "recommendation": "Enforce server-side authorization checks on all protected API endpoints."
    },
    {
        "question_id": "security_headers",
        "trigger_values": ["no"],
        "component": "backend",
        "stride": "Information Disclosure",
        "severity": "Low",
        "vulnerability": "Security headers are missing",
        "threat_statement": "Missing security headers may weaken browser-side protections.",
        "recommendation": "Enable appropriate security headers such as CSP, X-Frame-Options, and X-Content-Type-Options."
    },

    # =========================
    # Database Findings
    # =========================
    {
        "question_id": "database_encryption",
        "trigger_values": ["no"],
        "component": "database",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Database encryption is disabled",
        "threat_statement": "Sensitive data may be exposed if the database is compromised.",
        "recommendation": "Enable encryption at rest for sensitive database data."
    },
    {
        "question_id": "database_access_restricted",
        "trigger_values": ["no"],
        "component": "database",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Database access is not restricted",
        "threat_statement": "Unauthorized users or services may access sensitive database records.",
        "recommendation": "Restrict database access using network controls and least privilege database accounts."
    },
    {
        "question_id": "sql_parameterized",
        "trigger_values": ["no"],
        "component": "database",
        "stride": "Tampering",
        "severity": "High",
        "vulnerability": "SQL queries are not parameterized",
        "threat_statement": "Attackers may manipulate SQL queries to read, modify, or delete data.",
        "recommendation": "Use prepared statements or parameterized queries."
    },
    {
        "question_id": "database_backups",
        "trigger_values": ["no"],
        "component": "database",
        "stride": "Denial of Service",
        "severity": "Medium",
        "vulnerability": "Database backups are missing",
        "threat_statement": "The system may not recover properly from data loss, ransomware, or corruption.",
        "recommendation": "Perform regular database backups and test restoration procedures."
    },
    {
        "question_id": "database_auditing",
        "trigger_values": ["no"],
        "component": "database",
        "stride": "Tampering",
        "severity": "Medium",
        "vulnerability": "Database auditing is disabled",
        "threat_statement": "Unauthorized database changes may not be detected or traced.",
        "recommendation": "Enable database auditing for sensitive operations."
    },
    {
        "question_id": "database_monitoring",
        "trigger_values": ["no"],
        "component": "database",
        "stride": "Denial of Service",
        "severity": "Medium",
        "vulnerability": "Database resource monitoring is disabled",
        "threat_statement": "Database overload or abnormal resource usage may go undetected.",
        "recommendation": "Enable database monitoring and alerting for CPU, memory, connections, and slow queries."
    },

    # =========================
    # Authorization Findings
    # =========================
    {
        "question_id": "rbac_enabled",
        "trigger_values": ["no"],
        "component": "authorization",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "Role-based access control is not implemented",
        "threat_statement": "Users may gain access to functions or data beyond their intended permissions.",
        "recommendation": "Implement role-based access control for users and administrators."
    },
    {
        "question_id": "server_side_authorization",
        "trigger_values": ["no"],
        "component": "authorization",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "Server-side authorization checks are missing",
        "threat_statement": "Attackers may bypass client-side checks and access protected resources directly.",
        "recommendation": "Perform authorization checks on the server for every protected action."
    },
    {
        "question_id": "admin_function_access",
        "trigger_values": ["yes"],
        "component": "authorization",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "Normal users can access admin-only functions",
        "threat_statement": "Regular users may perform administrative actions without proper privileges.",
        "recommendation": "Restrict admin-only functions to authorized admin roles."
    },
    {
        "question_id": "protected_route_permissions",
        "trigger_values": ["no"],
        "component": "authorization",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "Protected routes do not check permissions",
        "threat_statement": "Users may access protected routes without proper authorization.",
        "recommendation": "Check permissions on every protected route."
    },
    {
        "question_id": "least_privilege",
        "trigger_values": ["no"],
        "component": "authorization",
        "stride": "Tampering",
        "severity": "Medium",
        "vulnerability": "Least privilege is not followed",
        "threat_statement": "Users or services may have more permissions than needed, increasing damage if compromised.",
        "recommendation": "Apply least privilege to user roles, service accounts, and database accounts."
    },

    # =========================
    # Admin Panel Findings
    # =========================
    {
        "question_id": "admin_authorization_checks",
        "trigger_values": ["no"],
        "component": "admin_panel",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "Admin authorization checks are missing",
        "threat_statement": "Users may gain unauthorized access to administrative functionality.",
        "recommendation": "Enforce server-side authorization checks before allowing admin actions."
    },
    {
        "question_id": "admin_force_browsing",
        "trigger_values": ["yes"],
        "component": "admin_panel",
        "stride": "Elevation of Privilege",
        "severity": "High",
        "vulnerability": "Admin panel is vulnerable to force browsing",
        "threat_statement": "Attackers may access admin pages directly by guessing or entering admin URLs.",
        "recommendation": "Protect every admin route with authentication and authorization checks."
    },
    {
        "question_id": "admin_mfa",
        "trigger_values": ["no"],
        "component": "admin_panel",
        "stride": "Spoofing",
        "severity": "High",
        "vulnerability": "Admin MFA is not required",
        "threat_statement": "Attackers who obtain admin credentials may access privileged functionality.",
        "recommendation": "Require MFA for all admin accounts."
    },
    {
        "question_id": "admin_audit_logging",
        "trigger_values": ["no"],
        "component": "admin_panel",
        "stride": "Information Disclosure",
        "severity": "Medium",
        "vulnerability": "Admin actions are not logged or audited",
        "threat_statement": "Unauthorized or suspicious admin activity may not be detected or investigated.",
        "recommendation": "Log and audit all sensitive admin actions."
    },
    {
        "question_id": "admin_sensitive_data_access",
        "trigger_values": ["yes"],
        "component": "admin_panel",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Sensitive admin data is accessible to non-admin users",
        "threat_statement": "Non-admin users may view sensitive reports or administrative data.",
        "recommendation": "Restrict sensitive admin data to authorized admin roles only."
    },

    # =========================
    # File Storage Findings
    # =========================
    {
        "question_id": "file_validation_method",
        "trigger_values": ["blacklist", "no_validation"],
        "component": "file_storage",
        "stride": "Tampering",
        "severity": "High",
        "vulnerability": "Weak file upload validation",
        "threat_statement": "Attackers may upload malicious files using bypass techniques such as double extensions or unsupported file types.",
        "recommendation": "Use strict whitelist-based file type validation."
    },
    {
        "question_id": "file_size_limit",
        "trigger_values": ["no"],
        "component": "file_storage",
        "stride": "Denial of Service",
        "severity": "Medium",
        "vulnerability": "File size limits are missing",
        "threat_statement": "Attackers may upload very large files and consume server storage or processing resources.",
        "recommendation": "Set maximum file size limits for uploads."
    },
    {
        "question_id": "malware_scanning",
        "trigger_values": ["no"],
        "component": "file_storage",
        "stride": "Tampering",
        "severity": "Medium",
        "vulnerability": "Uploaded files are not scanned for malware",
        "threat_statement": "Malicious files may be stored or distributed through the application.",
        "recommendation": "Scan uploaded files using malware detection tools."
    },
    {
        "question_id": "outside_web_root",
        "trigger_values": ["no"],
        "component": "file_storage",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Uploaded files are stored inside the web root",
        "threat_statement": "Uploaded files may be directly accessed or executed by attackers.",
        "recommendation": "Store uploaded files outside the web root and serve them through controlled endpoints."
    },
    {
        "question_id": "restricted_file_access",
        "trigger_values": ["no"],
        "component": "file_storage",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Public access to uploaded files is not restricted",
        "threat_statement": "Private or sensitive uploaded files may be accessed by unauthorized users.",
        "recommendation": "Restrict uploaded file access using authorization checks."
    },
    {
        "question_id": "filename_sanitization",
        "trigger_values": ["no"],
        "component": "file_storage",
        "stride": "Tampering",
        "severity": "Medium",
        "vulnerability": "Uploaded filenames are not sanitized",
        "threat_statement": "Attackers may use dangerous filenames to cause path traversal or overwrite files.",
        "recommendation": "Sanitize filenames and remove unsafe characters before storage."
    },
    {
        "question_id": "file_rename",
        "trigger_values": ["no"],
        "component": "file_storage",
        "stride": "Tampering",
        "severity": "Low",
        "vulnerability": "Uploaded files are not renamed before storage",
        "threat_statement": "Original filenames may be used to attempt conflicts, guessing, or unsafe file handling.",
        "recommendation": "Rename uploaded files using generated safe filenames."
    },

    # =========================
    # External Services Findings
    # =========================
    {
        "question_id": "api_keys_secure",
        "trigger_values": ["no"],
        "component": "external_services",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "API keys are stored insecurely",
        "threat_statement": "API keys stored in source code may be leaked through repositories or logs.",
        "recommendation": "Store API keys in environment variables or a secure secrets manager."
    },
    {
        "question_id": "third_party_validation",
        "trigger_values": ["no"],
        "component": "external_services",
        "stride": "Tampering",
        "severity": "Medium",
        "vulnerability": "Third-party responses are not validated",
        "threat_statement": "Tampered or unexpected third-party responses may affect application behavior.",
        "recommendation": "Validate external service responses before trusting them."
    },
    {
        "question_id": "external_https",
        "trigger_values": ["no"],
        "component": "external_services",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "External service communication does not use HTTPS",
        "threat_statement": "Data exchanged with external services may be intercepted.",
        "recommendation": "Use HTTPS for all external service communication."
    },
    {
        "question_id": "external_failure_handling",
        "trigger_values": ["no"],
        "component": "external_services",
        "stride": "Denial of Service",
        "severity": "Medium",
        "vulnerability": "External service failures are not handled safely",
        "threat_statement": "A third-party outage may cause application failures or degraded availability.",
        "recommendation": "Use timeouts, retries, fallback behavior, and graceful error handling."
    },
    {
        "question_id": "limited_api_permissions",
        "trigger_values": ["no"],
        "component": "external_services",
        "stride": "Information Disclosure",
        "severity": "Medium",
        "vulnerability": "API key permissions are too broad",
        "threat_statement": "Compromised API keys may expose or modify more data than necessary.",
        "recommendation": "Limit API key permissions using least privilege."
    },

    # =========================
    # Logging Findings
    # =========================
    {
        "question_id": "audit_logging",
        "trigger_values": ["no"],
        "component": "logging",
        "stride": "Repudiation",
        "severity": "High",
        "vulnerability": "Audit logging is disabled",
        "threat_statement": "Users may deny sensitive actions because there is no audit trail.",
        "recommendation": "Enable audit logging for authentication, authorization, and sensitive operations."
    },
    {
        "question_id": "login_attempt_logging",
        "trigger_values": ["no"],
        "component": "logging",
        "stride": "Repudiation",
        "severity": "Medium",
        "vulnerability": "Login attempts are not logged",
        "threat_statement": "Suspicious login attempts may not be detected or investigated.",
        "recommendation": "Log successful and failed login attempts."
    },
    {
        "question_id": "admin_action_logging",
        "trigger_values": ["no"],
        "component": "logging",
        "stride": "Repudiation",
        "severity": "Medium",
        "vulnerability": "Admin actions are not logged",
        "threat_statement": "Administrators may perform sensitive actions without traceability.",
        "recommendation": "Log all sensitive administrative actions."
    },
    {
        "question_id": "sensitive_log_values",
        "trigger_values": ["no"],
        "component": "logging",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Sensitive values may be written to logs",
        "threat_statement": "Logs may expose passwords, tokens, personal data, or secrets.",
        "recommendation": "Mask or remove sensitive values before writing logs."
    },
    {
        "question_id": "log_access_protected",
        "trigger_values": ["no"],
        "component": "logging",
        "stride": "Information Disclosure",
        "severity": "Medium",
        "vulnerability": "Log access is not protected",
        "threat_statement": "Unauthorized users may read sensitive log data.",
        "recommendation": "Restrict log access to authorized users only."
    },
    {
        "question_id": "log_retention",
        "trigger_values": ["no"],
        "component": "logging",
        "stride": "Repudiation",
        "severity": "Low",
        "vulnerability": "Log retention period is not defined",
        "threat_statement": "Important audit evidence may be unavailable during investigations.",
        "recommendation": "Define and enforce a log retention policy."
    },
        # =========================
    # Frontend Findings
    # =========================
    {
        "question_id": "frontend_sensitive_storage",
        "trigger_values": ["no"],
        "component": "frontend",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Sensitive data is stored in browser storage",
        "threat_statement": "Sensitive data stored in localStorage or sessionStorage may be exposed through browser attacks such as XSS.",
        "recommendation": "Avoid storing sensitive data in browser storage. Use secure, server-managed sessions or protected cookies."
    },
    {
        "question_id": "cookie_httponly",
        "trigger_values": ["no"],
        "component": "frontend",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Session cookie is missing HttpOnly",
        "threat_statement": "JavaScript may access session cookies if HttpOnly is not enabled, increasing the risk of cookie theft through XSS.",
        "recommendation": "Set the HttpOnly flag on session cookies."
    },
    {
        "question_id": "cookie_secure",
        "trigger_values": ["no"],
        "component": "frontend",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Session cookie is missing Secure flag",
        "threat_statement": "Session cookies may be transmitted over unencrypted connections if the Secure flag is not enabled.",
        "recommendation": "Set the Secure flag so cookies are only sent over HTTPS."
    },
    {
        "question_id": "cookie_samesite",
        "trigger_values": ["no"],
        "component": "frontend",
        "stride": "Spoofing",
        "severity": "Medium",
        "vulnerability": "Session cookie is missing SameSite protection",
        "threat_statement": "Missing SameSite protection may increase exposure to cross-site request forgery attacks.",
        "recommendation": "Set SameSite=Lax or SameSite=Strict for session cookies when appropriate."
    },
    {
        "question_id": "backend_validation",
        "trigger_values": ["no"],
        "component": "frontend",
        "stride": "Tampering",
        "severity": "High",
        "vulnerability": "Backend validation is missing for frontend input",
        "threat_statement": "Attackers may bypass client-side validation and submit malicious input directly to the backend.",
        "recommendation": "Always validate and sanitize input on the server side."
    },
    {
        "question_id": "csp_configured",
        "trigger_values": ["no"],
        "component": "frontend",
        "stride": "Information Disclosure",
        "severity": "Medium",
        "vulnerability": "Content Security Policy is not configured",
        "threat_statement": "Without CSP, the application may be more exposed to script injection and data theft risks.",
        "recommendation": "Configure a strong Content Security Policy to restrict untrusted scripts and resources."
    },
    # =========================
    # Deployment Findings
    # =========================
    {
        "question_id": "https_enabled",
        "trigger_values": ["no"],
        "component": "deployment",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "HTTPS is disabled",
        "threat_statement": "Sensitive information may be intercepted during network communication.",
        "recommendation": "Enable HTTPS across the entire application."
    },
    {
        "question_id": "hsts_enabled",
        "trigger_values": ["no"],
        "component": "deployment",
        "stride": "Tampering",
        "severity": "Medium",
        "vulnerability": "HSTS is disabled",
        "threat_statement": "Users may be vulnerable to protocol downgrade or man-in-the-middle attacks.",
        "recommendation": "Enable HTTP Strict Transport Security."
    },
    {
        "question_id": "deployment_rate_limiting",
        "trigger_values": ["no"],
        "component": "deployment",
        "stride": "Denial of Service",
        "severity": "Medium",
        "vulnerability": "Deployment-level rate limiting is disabled",
        "threat_statement": "The application may be more vulnerable to high-volume request attacks.",
        "recommendation": "Enable deployment-level rate limiting using a proxy, WAF, or gateway."
    },
    {
        "question_id": "env_secrets",
        "trigger_values": ["no"],
        "component": "deployment",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Secrets are not stored in environment variables or secret storage",
        "threat_statement": "Secrets may be exposed through source code, configuration files, or repositories.",
        "recommendation": "Store secrets in environment variables or a secrets manager."
    },
    {
        "question_id": "default_credentials_removed",
        "trigger_values": ["no"],
        "component": "deployment",
        "stride": "Spoofing",
        "severity": "High",
        "vulnerability": "Default credentials are still enabled",
        "threat_statement": "Attackers may log in using known default usernames and passwords.",
        "recommendation": "Remove or change all default credentials before deployment."
    },
    {
        "question_id": "debug_disabled",
        "trigger_values": ["no"],
        "component": "deployment",
        "stride": "Information Disclosure",
        "severity": "High",
        "vulnerability": "Production debug settings are enabled",
        "threat_statement": "Debug mode may expose stack traces, secrets, file paths, or internal application details.",
        "recommendation": "Disable debug mode in production environments."
    }
]


def generate_findings(components, threats, answers):
    """
    Generate security findings from questionnaire answers.
    """

    findings = []

    for rule in FINDING_RULES:
        question_id = rule["question_id"]
        component = rule["component"]
        stride = rule["stride"]

        if component not in components:
            continue

        if component not in threats:
            continue

        if stride not in threats[component]:
            continue

        if question_id not in answers:
            continue

        if answers[question_id] in rule["trigger_values"]:
            findings.append({
                "component": component,
                "stride": stride,
                "severity": rule["severity"],
                "vulnerability": rule["vulnerability"],
                "threat_statement": rule["threat_statement"],
                "recommendation": rule["recommendation"]
            })

    return findings