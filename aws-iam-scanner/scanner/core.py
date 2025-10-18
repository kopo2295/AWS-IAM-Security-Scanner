import boto3
from scanner.policies import is_policy_too_permissive
from datetime import datetime, timezone

class IAMScanner:
    def __init__(self, region_name="us-east-1"):
        self.iam = boto3.client('iam', region_name=region_name)

    def list_roles(self):
        response = self.iam.list_roles()
        return response.get('Roles', [])

    def detect_inactive_users(self, days_threshold: int = 90):
        users = self.iam.list_users()['Users']
        findings = []

        for user in users:
            username = user['UserName']
            last_login = user.get('PasswordLastUsed')

            if not last_login:
                findings.append({
                    "user":username,
                    "issue":"Never logged in"
                })
                continue


            last_login = last_login.replace(tzinfo=timezone.utc)
            now = datetime.now(timezone.utc)
            inactive_days = (now - last_login).days

            if inactive_days > days_threshold:
                findings.append({
                    "user":username,
                    "last_login": str(last_login),
                    "issue": f"Inactive for {inactive_days} days"
                })
        return findings



    def run_scan(self):
        findings = []
        roles = self.list_roles()

        for role in roles:
            role_name = role['RoleName']
            policies = self.iam.list_attached_role_policies(RoleName=role_name).get('AttachedPolicies',[])

            for policy in policies:
                policy_arn= policy['PolicyArn']
                default_version_id = self.iam.get_policy(PolicyArn=policy_arn)['Policy']['DefaultVersionId']

                policy_doc = self.iam.get_policy_version(
                    PolicyArn=policy_arn,
                    VersionId=default_version_id
                )['PolicyVersion']['Document']

                if is_policy_too_permissive(policy_doc):
                    findings.append({
                        "role": role_name,
                        "policy": policy['PolicyName'],
                        "issue": "Too permissive (contains *)"

                    })
        return findings
