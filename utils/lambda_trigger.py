import requests
import json
import traceback

API_ENDPOINT = 'https://loo5i6d89c.execute-api.us-east-2.amazonaws.com/default/myLambdaFunction'

def trigger_lambda(filename, emails):
    try:
        payload = {
            'filename': filename,
            'emails': emails
        }

        headers = {
            'Content-Type': 'application/json'
        }

        response = requests.post(API_ENDPOINT, data=json.dumps(payload), headers=headers)

        print(f"[INFO] Lambda API Response Code: {response.status_code}")
        print(f"[INFO] Lambda API Response Body: {response.text}")

        if response.status_code != 200:
            print("[WARNING] Lambda API returned non-200 status.")

    except Exception as e:
        print("[ERROR] Failed to call Lambda API Gateway:", str(e))
        traceback.print_exc()
