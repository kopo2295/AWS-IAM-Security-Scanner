# AWS IAM Security Scanner
A Python-based tool to scan AWS IAM roles and users for potential security risks such as:
-Too permissive IAM policies
-Inactive users
-Users without MFA
-Dashboard reporting with Streamlit

## Features
Detect overly permissive IAM policies
Identify inactive users based on password last used
Check users without Multi-Factor Authentication(MFA)
View all findings in an interactive **Streamlit dashboard**
Export reportsmas **JSON** or **CSV**

## Requirements
Install dependencies using `pip`:
```bash
pip install -r requirements.txt
