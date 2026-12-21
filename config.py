# config.py
import boto3

# OOPS! I hardcoded my credentials here!
AWS_ACCESS_KEY_ID = "AKIAQ3EGTF7XKLMN2PRS"

def connect_to_s3():
    return boto3.client('s3', aws_access_key_id=AWS_ACCESS_KEY_ID)
