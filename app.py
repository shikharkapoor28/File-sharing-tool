from flask import Flask, render_template, request, redirect, flash
from utils.s3_upload import upload_to_s3, delete_from_s3  
from utils.lambda_trigger import trigger_lambda
import os
import mysql.connector
from datetime import datetime
import traceback
from utils.db_config import db_config
from urllib.parse import unquote_plus
from urllib.parse import unquote



app = Flask(__name__)
app.secret_key = "supersecretkey"  

# Set your MySQL config
db_config = {
    'host': 'database-1.cb0q8kmc6da5.us-east-2.rds.amazonaws.com',
    'user': 'admin',
    'password': 'Enter_your_password',
    'database': 'file_sharing_db',
}

print("[DEBUG] Calling insert_metadata")

def insert_metadata(filename, file_url, recipients):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        print("[DEBUG] Connected to DB, about to insert:")
        print("   filename:", filename)
        print("   file_url:", file_url)
        print("   recipients:", recipients)

        # Insert metadata
        insert_query = """
        INSERT INTO file_metadata (filename, file_url, recipients, uploaded_at)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(insert_query, (
            filename,
            file_url,
            ', '.join(recipients),
            datetime.now()
        ))

        #EXTRA CREDIT
        for email in recipients:
            cursor.execute("""
                INSERT INTO file_clicks (file_name, recipient_email, clicked)
                VALUES (%s, %s, %s)
            """, (filename, email, False))

        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"[ERROR] Failed to insert metadata: {e}")
        traceback.print_exc()


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get file and email inputs
        file = request.files.get('file')
        emails = [request.form.get(f'email{i}') for i in range(1, 6)]
        emails = [email for email in emails if email]

        if not file or not emails:
            flash("Please upload a file and enter at least one email address.")
            return redirect('/')

        filename = file.filename
        file_url = upload_to_s3(file, filename)

        print(filename,emails)
        # Trigger Lambda for email
        trigger_lambda(filename, emails)

        # Insert metadata & clicks
        insert_metadata(filename, file_url, emails)

        flash(f"File uploaded and emails sent to: {', '.join(emails)}")
        return redirect('/')

    return render_template('index.html')


# EXTRA CREDIT
@app.route('/track_click/<filename>/<email>')
def track_click(filename, email):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        # Mark this recipient as clicked
        cursor.execute("""
            UPDATE file_clicks 
            SET clicked = TRUE 
            WHERE file_name = %s AND recipient_email = %s
        """, (filename, email))
        conn.commit()

        # Check if all recipients have clicked
        cursor.execute("""
            SELECT COUNT(*) FROM file_clicks 
            WHERE file_name = %s AND clicked = FALSE
        """, (filename,))
        remaining = cursor.fetchone()[0]

        if remaining == 0:
            # Delete file from S3
            delete_from_s3(filename)

            # Update metadata table to mark as deleted
            cursor.execute("""
                UPDATE file_metadata
                SET is_deleted = 1, deleted_at = %s
                WHERE filename = %s
            """, (datetime.now(), filename))
            conn.commit()

        cursor.close()
        conn.close()
    except Exception as e:
        print(f"[ERROR] in track_click route: {e}")

    # Redirect to the actual file
    return redirect(f"https://skapoor2.s3.amazonaws.com/{filename}")  # Replace with BUCKET_NAME if needed

@app.route('/track_click_redirect')
def track_click_redirect():
    encoded_url = request.args.get('url')
    email = request.args.get('email')
    filename = request.args.get('filename')
    decoded_url = unquote_plus(encoded_url)
    # update click tracking here if needed

    track_click(filename, email)

    return render_template('redirecting.html', url=decoded_url)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)

