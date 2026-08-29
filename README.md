# Automated Static Web Hosting using Amazon S3 and Python Boto3

## 1. Project Title
**Automated Static Web Hosting using SDK (Python Boto3)**

## 2. Objective
The objective of this project is to automate the deployment of a static website to Amazon S3 using the Python Boto3 SDK.

## 3. AWS Services
- Amazon S3
- AWS IAM
- Python Boto3 SDK

## 4. Project Architecture
User -> Python Boto3 Script -> Amazon S3 -> Static Website

## 5. Features
- Responsive static website
- Automated upload of website files
- MIME/content-type detection
- IAM-based access control
- S3 static website hosting

## 6. Prerequisites
- AWS account
- Python 3.10+
- AWS CLI configured with an IAM user/role that has only the permissions required for this project
- Boto3

Install dependencies:
```bash
pip install -r requirements.txt
```

## 7. Setup
### Step 1: Create an S3 bucket
Create a globally unique bucket name, for example:
`clouddeploy-capstone-<your-unique-suffix>`

Choose your AWS region.

### Step 2: Configure AWS credentials
Use the AWS CLI configuration rather than putting access keys in this repository:
```bash
aws configure
```
Verify:
```bash
aws sts get-caller-identity
```

### Step 3: Set environment variables
Windows PowerShell:
```powershell
$env:S3_BUCKET_NAME="YOUR-UNIQUE-BUCKET-NAME"
$env:AWS_REGION="ap-south-1"
```

Windows CMD:
```cmd
set S3_BUCKET_NAME=YOUR-UNIQUE-BUCKET-NAME
set AWS_REGION=ap-south-1
```

Linux/macOS:
```bash
export S3_BUCKET_NAME="YOUR-UNIQUE-BUCKET-NAME"
export AWS_REGION="ap-south-1"
```

### Step 4: Upload website
Run:
```bash
python upload_to_s3.py
```

## 8. S3 Website Configuration
In the S3 console:
1. Open the bucket.
2. Go to Properties.
3. Enable Static website hosting.
4. Set `index.html` as the index document.
5. Configure access according to your AWS account's current S3 website/public-access policy.

For production, prefer CloudFront + HTTPS and keep the S3 bucket private where possible.

## 9. IAM Permissions
For a simple deployment role/user, grant only the required permissions. Typical actions are:
- `s3:PutObject`
- `s3:ListBucket` (only if needed)
- `s3:GetBucketLocation` (if needed)

Avoid using the AWS root account for deployment.

## 10. Expected Output
The script prints:
```text
Uploading index.html...
Uploading style.css...
Uploading script.js...
All files uploaded successfully.
```

## 11. Result
After configuration, the uploaded files can be served as a static website from S3. The project demonstrates how an SDK can automate repetitive cloud deployment tasks.

## 12. Future Scope
- Add CloudFront CDN
- Add HTTPS with CloudFront
- Add CI/CD using GitHub Actions or AWS CodePipeline
- Add automatic cache invalidation
- Add custom domain

## 13. Conclusion
This project demonstrates automated static website deployment using Amazon S3 and the Python Boto3 SDK while following basic AWS security practices.
