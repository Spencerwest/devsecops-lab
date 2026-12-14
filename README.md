# DevSecOps Lab

> ⚠️ **Intentionally vulnerable — for education only. Never deploy this.**

This repository is a practice target for learning DevSecOps security scanning using
free alternatives to GitHub Advanced Security. It contains deliberately insecure
code, dependencies, container and infrastructure configuration, and fake secrets.

**Do not run, deploy, or reuse any of this in a real environment.**
All credentials in this repo are fake/example values (e.g. AWS's documented example keys).

## Tools

| Tool | Purpose |
|------|---------|
| [Semgrep](https://semgrep.dev) | Static analysis (SAST): SQL injection, command injection, hardcoded secrets |
| [Trivy](https://trivy.dev) | Vulnerable dependencies (`requirements.txt`), Dockerfile and Terraform misconfigurations |
| [Gitleaks](https://github.com/gitleaks/gitleaks) | Secret scanning |

The workflow in [`.github/workflows/security.yml`](.github/workflows/security.yml) runs all three on
every push, pull request, and manual dispatch, and uploads SARIF results to the
**Security → Code scanning** tab.

## Intentionally vulnerable files

- `app.py` — hardcoded fake secrets, SQL injection, command injection
- `requirements.txt` — outdated packages with known CVEs
- `Dockerfile` — old base image, runs as root
- `main.tf` — public-read S3 bucket, security group open to 0.0.0.0/0 on all ports
