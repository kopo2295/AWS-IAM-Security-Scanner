import boto3

def check_users_without_mfa():
    iam_client = boto3.client('iam')

    try:
        #get all IAM users
        users_response = iam_client.list_users()
        users = users_response['Users']

        print("\n Checking MFA status for IAM users...")
        users_without_mfa = []

        for user in users:
            username = user ['UserName']
            mfa_devices = iam_client.list_mfa_devices(UserName=username)

            if not mfa_devices['MFADevices']:
                users_without_mfa.append(username)

        if users_without_mfa:
            print("\n[!] Users without MFA enabled:")
            for user in users_without_mfa:
                print(f" -{user}")
        else:
            print("\n[+]All users have MFA enabled.")

        return users_without_mfa

    except Exception as e:
        print(f"[!] Error checking MFA status: {e}")
        return []

