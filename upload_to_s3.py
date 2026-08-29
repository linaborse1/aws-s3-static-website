import os
import mimetypes
import boto3
from botocore.exceptions import ClientError

BUCKET_NAME = os.environ.get("S3_BUCKET_NAME", "YOUR-UNIQUE-BUCKET-NAME")
REGION = os.environ.get("AWS_REGION", "ap-south-1")
WEBSITE_FILES = ["index.html", "style.css", "script.js"]

s3 = boto3.client("s3", region_name=REGION)

def upload_files():
    for filename in WEBSITE_FILES:
        content_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
        print(f"Uploading {filename}...")
        s3.upload_file(
            filename,
            BUCKET_NAME,
            filename,
            ExtraArgs={"ContentType": content_type}
        )
    print("All files uploaded successfully.")
    print(f"Bucket: {BUCKET_NAME}")

if __name__ == "__main__":
    try:
        upload_files()
    except ClientError as exc:
        print("AWS error:", exc)
        raise SystemExit(1)
