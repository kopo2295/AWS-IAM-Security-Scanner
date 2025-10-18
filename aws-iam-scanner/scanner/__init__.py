import boto3

class IAMScanner:
    def __init__(self, region_name="us-east-1"):
        self.iam = boto3.client('iam', region_name=region_name)
