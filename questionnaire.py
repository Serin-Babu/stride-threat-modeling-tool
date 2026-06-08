QUESTION_BANK = {
    "frontend": [
        {
            "id": "frontend_sensitive_storage",
            "question": "Is sensitive data avoided in browser localStorage/sessionStorage?",
            "type": "yes_no"
        },
        {
            "id": "cookie_httponly",
            "question": "Is the session cookie protected with HttpOnly?",
            "type": "yes_no"
        },
        {
            "id": "cookie_secure",
            "question": "Is the session cookie protected with Secure?",
            "type": "yes_no"
        },
        {
            "id": "cookie_samesite",
            "question": "Is the session cookie protected with SameSite?",
            "type": "yes_no"
        },
        {
            "id": "backend_validation",
            "question": "Is client-side input also validated on the backend?",
            "type": "yes_no"
        },
        {
            "id": "csp_configured",
            "question": "Is Content Security Policy (CSP) configured?",
            "type": "yes_no"
        }
    ],

    "backend": [
        {
            "id": "input_validation",
            "question": "Is input validated and sanitized?",
            "type": "yes_no"
        },
        {
            "id": "parameterized_queries",
            "question": "Are database queries parameterized?",
            "type": "yes_no"
        },
        {
            "id": "safe_errors",
            "question": "Are detailed error messages hidden from users?",
            "type": "yes_no"
        },
        {
            "id": "api_rate_limiting",
            "question": "Is API rate limiting enabled?",
            "type": "yes_no"
        },
        {
            "id": "api_authorization",
            "question": "Are authorization checks enforced on protected API endpoints?",
            "type": "yes_no"
        },
        {
            "id": "security_headers",
            "question": "Are security headers enabled?",
            "type": "yes_no"
        }
    ],

    "database": [
        {
            "id": "database_sensitive_data",
            "question": "Does the database store sensitive data?",
            "type": "yes_no"
        },
        {
            "id": "database_encryption",
            "question": "Is database encryption enabled?",
            "type": "yes_no"
        },
        {
            "id": "database_access_restricted",
            "question": "Is database access restricted?",
            "type": "yes_no"
        },
        {
            "id": "sql_parameterized",
            "question": "Are SQL queries parameterized?",
            "type": "yes_no"
        },
        {
            "id": "database_backups",
            "question": "Are regular database backups performed?",
            "type": "yes_no"
        },
        {
            "id": "database_auditing",
            "question": "Is database auditing enabled?",
            "type": "yes_no"
        },
        {
            "id": "database_monitoring",
            "question": "Is database resource monitoring enabled?",
            "type": "yes_no"
        }
    ],

    "authentication": [
        {
            "id": "mfa_enabled",
            "question": "Is MFA enabled?",
            "type": "yes_no"
        },
        {
            "id": "auth_passwords_hashed_salted",
            "question": "Are passwords salted and hashed?",
            "type": "yes_no"
        },
        {
            "id": "password_complexity",
            "question": "Is password complexity enforced?",
            "type": "yes_no"
        },
        {
            "id": "login_rate_limiting",
            "question": "Is login rate limiting enabled?",
            "type": "yes_no"
        },
        {
            "id": "jwt_validation",
            "question": "Are JWT tokens properly signed and validated?",
            "type": "yes_no"
        },
        {
            "id": "password_reset_method",
            "question": "What password reset method is used?",
            "type": "choice",
            "options": [
                "otp",
                "reset_link",
                "both",
                "not_available"
            ]
        }
    ],

    "authorization": [
        {
            "id": "rbac_enabled",
            "question": "Are role-based access controls implemented?",
            "type": "yes_no"
        },
        {
            "id": "server_side_authorization",
            "question": "Are authorization checks performed on the server side?",
            "type": "yes_no"
        },
        {
            "id": "admin_function_access",
            "question": "Can normal users access admin-only functions?",
            "type": "yes_no"
        },
        {
            "id": "protected_route_permissions",
            "question": "Are permissions checked for every protected route?",
            "type": "yes_no"
        },
        {
            "id": "least_privilege",
            "question": "Is least privilege followed for user roles?",
            "type": "yes_no"
        }
    ],

    "admin_panel": [
        {
            "id": "admin_authorization_checks",
            "question": "Are authorization checks enforced before accessing admin functionality?",
            "type": "yes_no"
        },
        {
            "id": "admin_force_browsing",
            "question": "Can the admin panel be accessed through force browsing?",
            "type": "yes_no"
        },
        {
            "id": "admin_mfa",
            "question": "Is MFA required for admin accounts?",
            "type": "yes_no"
        },
        {
            "id": "admin_audit_logging",
            "question": "Are admin actions logged and audited?",
            "type": "yes_no"
        },
        {
            "id": "admin_public_access",
            "question": "Is the admin panel publicly accessible from the internet?",
            "type": "yes_no"
        },
        {
            "id": "admin_sensitive_data_access",
            "question": "Can sensitive admin reports or data be accessed by non-admin users?",
            "type": "yes_no"
        }
    ],

    "file_storage": [
        {
            "id": "file_validation_method",
            "question": "What methodology is used for file upload validation?",
            "type": "choice",
            "options": [
                "whitelist",
                "blacklist",
                "no_validation"
            ]
        },
        {
            "id": "file_size_limit",
            "question": "Are uploaded file sizes limited?",
            "type": "yes_no"
        },
        {
            "id": "malware_scanning",
            "question": "Are uploaded files scanned for malware?",
            "type": "yes_no"
        },
        {
            "id": "outside_web_root",
            "question": "Are uploaded files stored outside the web root?",
            "type": "yes_no"
        },
        {
            "id": "restricted_file_access",
            "question": "Is public access to uploaded files restricted?",
            "type": "yes_no"
        },
        {
            "id": "filename_sanitization",
            "question": "Are file names sanitized before storage?",
            "type": "yes_no"
        },
        {
            "id": "file_rename",
            "question": "Are uploaded files renamed before storage?",
            "type": "yes_no"
        }
    ],

    "external_services": [
        {
            "id": "api_keys_secure",
            "question": "Are API keys stored securely outside the source code?",
            "type": "yes_no"
        },
        {
            "id": "third_party_validation",
            "question": "Are third-party service responses validated?",
            "type": "yes_no"
        },
        {
            "id": "external_https",
            "question": "Is HTTPS used for external service communication?",
            "type": "yes_no"
        },
        {
            "id": "external_failure_handling",
            "question": "Are external service failures handled safely?",
            "type": "yes_no"
        },
        {
            "id": "limited_api_permissions",
            "question": "Are permissions for API keys limited?",
            "type": "yes_no"
        }
    ],

    "logging": [
        {
            "id": "audit_logging",
            "question": "Is audit logging enabled?",
            "type": "yes_no"
        },
        {
            "id": "login_attempt_logging",
            "question": "Are login attempts logged?",
            "type": "yes_no"
        },
        {
            "id": "admin_action_logging",
            "question": "Are admin actions logged?",
            "type": "yes_no"
        },
        {
            "id": "sensitive_log_values",
            "question": "Are sensitive values avoided in logs?",
            "type": "yes_no"
        },
        {
            "id": "log_access_protected",
            "question": "Are logs protected from unauthorized access?",
            "type": "yes_no"
        },
        {
            "id": "log_retention",
            "question": "Are logs retained for a defined period?",
            "type": "yes_no"
        }
    ],

    "deployment": [
        {
            "id": "https_enabled",
            "question": "Is HTTPS enabled?",
            "type": "yes_no"
        },
        {
            "id": "hsts_enabled",
            "question": "Is HSTS enabled?",
            "type": "yes_no"
        },
        {
            "id": "deployment_rate_limiting",
            "question": "Is rate limiting enabled at the deployment level?",
            "type": "yes_no"
        },
        {
            "id": "env_secrets",
            "question": "Are environment variables used for secrets?",
            "type": "yes_no"
        },
        {
            "id": "default_credentials_removed",
            "question": "Are default credentials removed?",
            "type": "yes_no"
        },
        {
            "id": "debug_disabled",
            "question": "Are production debug settings disabled?",
            "type": "yes_no"
        }
    ]
}


CONDITIONAL_QUESTIONS = {
    "otp": [
        {
            "id": "otp_length_secure",
            "question": "Is the OTP at least 6 digits?",
            "type": "yes_no"
        },
        {
            "id": "otp_expiry",
            "question": "Does the OTP expire?",
            "type": "yes_no"
        }
    ],

    "reset_link": [
        {
            "id": "reset_link_expiry",
            "question": "Does the reset link expire?",
            "type": "yes_no"
        },
        {
            "id": "reset_link_single_use",
            "question": "Is the reset link single-use?",
            "type": "yes_no"
        }
    ]
}