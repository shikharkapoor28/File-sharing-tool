# ☁️ Cloud File Sharing Tool

This project is a **cloud-based file sharing application** built as part of a multi-week individual project at the University of Alabama at Birmingham (UAB). It demonstrates a full-stack solution using AWS services to allow users to upload a file and send it to multiple recipients via email.

<img width="1542" height="1068" alt="image" src="https://github.com/user-attachments/assets/433f552e-11ef-43d4-be41-b487dc22e1a2" />


---

## 📌 Project Overview

Users can:
- Upload a file via a web interface
- Enter up to 5 email addresses
- Automatically send a download link to recipients via email
- Track uploaded files in a cloud database
- [Extra credit] Automatically delete the file once all recipients have clicked the link

---

## 🛠️ Tech Stack

| Component        | Technology Used                      |
|------------------|--------------------------------------|
| Web Server       | AWS EC2 (Flask-based Python app)     |
| File Storage     | AWS S3                               |
| Email Service    | AWS SES (triggered via Lambda)       |
| Backend Trigger  | AWS Lambda                           |
| Metadata Storage | AWS RDS (MySQL) or DynamoDB          |
| Frontend         | HTML, CSS (Bootstrap for styling)    |

---

## 💻 Features

- 🔒 Secure file upload and email sharing (up to 5 emails)
- ☁️ File stored in S3 bucket with metadata in DB
- 📩 Email link generation using SES + Lambda
- 🧠 Smart link tracking for file access
- ♻️ [Extra credit] File auto-deletion once all users have accessed it

---

## 🚀 How to Run

### 🔧 Prerequisites
- AWS account with SES, S3, Lambda, EC2, and RDS or DynamoDB configured
- Flask installed on EC2
- Verified sender email in SES (sandbox mode)

### 📂 Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/cloud-file-share.git
   cd cloud-file-share
