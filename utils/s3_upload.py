import boto3
import os

BUCKET_NAME = 'skapoor2'


AWS_ACCESS_KEY_ID = 'Enter_your_access_key'
AWS_SECRET_ACCESS_KEY = 'Enter_your_secret_key'
AWS_REGION = 'us-east-2'  # replace if different

def upload_to_s3(file_obj, filename):
    s3 = boto3.client(
        's3',
        region_name=AWS_REGION,
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY
    )
    s3.upload_fileobj(
        file_obj,
        BUCKET_NAME,
        filename,
        ExtraArgs={'ContentDisposition': 'attachment'}
    )
    file_url = f"https://{BUCKET_NAME}.s3.{AWS_REGION}.amazonaws.com/{filename}"
    return file_url

def delete_from_s3(filename):
    s3 = boto3.client(
        's3',
        region_name=AWS_REGION,
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY
    )
    s3.delete_object(Bucket=BUCKET_NAME, Key=filename)
    print(f"[INFO] Deleted file: {filename}")
