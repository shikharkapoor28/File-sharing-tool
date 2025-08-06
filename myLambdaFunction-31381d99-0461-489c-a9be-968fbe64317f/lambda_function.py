import boto3
import json
import urllib.parse
import traceback

# Constants
BUCKET_NAME = 'skapoor2'
SENDER_EMAIL = 'shikhar.kapoor28@gmail.com'
REGION = 'us-east-2'

# Initialize SES client
ses = boto3.client('ses', region_name=REGION)

def lambda_handler(event, context):
    print("[INFO] Lambda triggered. Event received:", json.dumps(event))

    try:
        # Handle direct or API Gateway (proxy) input
        if isinstance(event.get("body"), str):
            body = json.loads(event["body"])
        else:
            body = event

        filename = body.get("filename")
        email_list = body.get("emails", [])

        if not filename or not email_list:
            return {
                "statusCode": 400,
                "body": json.dumps("Missing required fields: 'filename' or 'emails'")
            }

        subject = f"File Shared: {filename}"

        for email in email_list:
            public_url = f"https://{BUCKET_NAME}.s3.{REGION}.amazonaws.com/{urllib.parse.quote(filename)}"

            # Optional: wrap with your tracking server
            tracking_url = (
                f"http://18.218.130.59:5000/track_click_redirect"
                f"?url={urllib.parse.quote_plus(public_url)}"
                f"&filename={urllib.parse.quote(filename)}"
                f"&email={urllib.parse.quote(email)}"
            )

            body_text = (
                f"Hi,\n\n"
                f"A file has been shared with you: {filename}\n\n"
                f"Click the link below to download:\n{tracking_url}\n\n"
                f"Best regards,\nFile Sharing Service"
            )

            print(f"[INFO] Sending email to {email}")
            print(f"[DEBUG] Email body:\n{body_text}")

            response = ses.send_email(
                Source=SENDER_EMAIL,
                Destination={'ToAddresses': [email]},
                Message={
                    'Subject': {'Data': subject},
                    'Body': {'Text': {'Data': body_text}}
                }
            )

            print(f"[SUCCESS] Email sent to {email}. Message ID: {response['MessageId']}")

        return {
            'statusCode': 200,
            'body': json.dumps("All emails sent successfully.")
        }

    except Exception as e:
        print("[ERROR] Exception during email sending:", str(e))
        traceback.print_exc()
        return {
            'statusCode': 500,
            'body': json.dumps(f"Failed to send emails: {str(e)}")
        }
