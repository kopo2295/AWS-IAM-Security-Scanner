import boto3

def list_iam_users():
    iam_client = boto3.client('iam')

    try:
        response = iam_client.list_users()
        users = response['Users']

        print("\n[*] IAM Users Found:")
        for user in users:
            print(f"- {user['UserName']} (Created: {user['CreateDate']})")
    except Exception as e:
        print(f" [!] Error fetching IAM users: {e}")
