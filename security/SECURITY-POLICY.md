
# NRB Banking Platform - Security Policy

## 1. Secret Management
- No passwords or API keys in source code.
- No .env files committed to Git.
- Secrets must be stored in approved secret stores.
- Exposed credentials must be rotated immediately.

## 2. Source Code Security
- Bandit scans Python source code.
- Pull requests require security review.
- High-risk findings must be resolved before merge.

## 3. Dependency Security
- pip-audit checks Python dependencies.
- Vulnerable dependencies must be upgraded or mitigated.
- Dependency changes require tests.

## 4. Container Security
- Use minimal base images.
- Run application as non-root.
- Scan images before release.
- Do not use privileged containers unnecessarily.

## 5. Infrastructure Security
- Terraform must be reviewed.
- Public database access is prohibited.
- IAM permissions must follow least privilege.
- Network access must be restricted.

## 6. Auditability
- Retain security scan reports.
- Retain SBOM artifacts.
- Record remediation decisions.
- Review exceptions periodically.

## 7. Security Gate
- Critical vulnerabilities: block release.
- High vulnerabilities: block release unless an
  approved exception exists.
- Exposed secrets: block merge and rotate credentials.
