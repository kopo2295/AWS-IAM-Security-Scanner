import yaml
import os

from scanner.core import IAMScanner
from scanner.reporting import ReportManager
from scanner.utils.emailer import send_email

def load_config(path="config.yaml"):
    if not os.path.exists(path):
        raise FileNotFoundError("Missing config.yaml. Please create one.")
    with open(path, "r") as f:
        return yaml.safe_load(f)

def main():
    config = load_config()

    region = config.get("region", "us-east-1")
    threshold = config.get("threshold_days", 90)
    report_format = config.get("report_format", "json")
    report_path = config.get("report_path", "reports/findings")

    print(f"[*] Starting IAM scan in region: {region}")

    #initialize scanner
    scanner = IAMScanner(region_name=region)
    findings = scanner.run_scan()

    #save findings
    reporter = ReportManager(
        output_path=report_path,
        report_format=report_format
    )
    reporter.save_findings(findings)

    #detect inactive users
    inactive_users = scanner.detect_inactive_user(days_threshold=threshold)
    findings.extend(inactive_users)

    #send email if issues found
    if findings:
        send_email(
            subject="IAM Scanner Alert",
            body=f"{len(findings)} issues found.",
            to="your@email.com"
        )

if __name__=="__main__":
    main()
