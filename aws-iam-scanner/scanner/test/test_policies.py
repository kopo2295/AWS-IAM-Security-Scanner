from scanner.policies import is_policy_too_permissive

def test_permissive_policy():
    policy = {
        "Statement":[
            {
                "Effect": "Allow",
                "Action": "*",
                "Resource": "*"
            }
        ]


    }
    assert is_policy_too_permissive(policy)


def test_safe_policy():
    policy = {
        "Statement": [
            {
                "Effect": "Allow",
                "Action": "s3:ListBucket",
                "Resource": "arn:aws:s3:::my-bucket"

             }

        ]
    }
    assert not is_policy_too_permissive(policy)
