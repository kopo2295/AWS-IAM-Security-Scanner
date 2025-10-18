import boto3

def send_email(subject, body, to_address):
    ses = boto3.client('ses')
    try:
        response = ses.send_email(
            Source=to_address,
            Destination={'ToAddresses': [to_address]},
            Message={
                'Subject': {'Data': subject},
                'Body': {'Text': {'Data': body}}

            }
        )
        print(f"[+] Email sent to {to_address}. Message ID: {response['MessageId']}")
    except Exception as e:
        print(f"[!]Failed to send email: {e}")
