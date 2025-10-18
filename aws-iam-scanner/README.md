# AWS IAM Security Scanner
a python-based tool to scan AWS IAM resources for common security misconfigurations, such as :
-Overly permissive IAM policies
-Inactive IAM users
-IAM users without MFA
-Optional dashboard using Streamlit
-Configurable thresholds and reporting

---
## Features
- Detect overly permissive IAM roles (`*` in policy `Action` or `Resources`)
- Identify users who have never logged in or are inactive for a specified number of days
- Detect IAM users without MFA enabled
- Email alert support via AWS SES
- Streamlit dashboard to visualize IAM issues

---
## Getting started
### Clone the repo
```bash
git clone https://github.com/kopo2295/iam-security-scanner.git
cd iam-security-scanner
```

### Install dependencies
```bash
pip install -r requirements.txt
```
