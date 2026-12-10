# AWS File Upload System with S3, Lambda and SNS

A portfolio-ready demo of an event-driven AWS file upload workflow.

## Architecture
1. A Flask upload page runs on an Amazon EC2 instance.
2. The EC2 instance uses an IAM instance role to put objects into a private S3 bucket.
3. S3 sends `ObjectCreated` events for the `uploads/` prefix to AWS Lambda.
4. Lambda publishes the uploaded bucket and object key to an Amazon SNS topic.
5. SNS emails subscribers after they confirm their email subscription.

## AWS services
Amazon EC2, Amazon S3, AWS Lambda, Amazon SNS, AWS IAM and AWS CloudFormation.

## Folder structure
- `cloudformation/file-upload-lambda-sns.yaml` — deploys the AWS infrastructure and bootstraps the EC2 Flask app.
- `application/app.py` and `application/templates/index.html` — readable reference application files for local development.
- `screenshots/` — add your own AWS console screenshots here.

## Deploy
1. Open AWS CloudFormation in `us-east-1`.
2. Create a stack and upload `cloudformation/file-upload-lambda-sns.yaml`.
3. Provide a globally unique lowercase S3 bucket name, your notification email, and an HTTP CIDR.
4. For safer access, set `AllowedHttpCIDR` to your public IPv4 address with `/32` (example format: `203.0.113.10/32`). Avoid `0.0.0.0/0` except for a temporary demo.
5. Wait for `CREATE_COMPLETE`.
6. Confirm the SNS subscription email. Check spam/junk if needed.
7. Open the `ApplicationURL` in CloudFormation Outputs and upload a supported file.
8. Verify the file under the S3 bucket's `uploads/` prefix and inspect Lambda logs in CloudWatch.

## Supported file types
TXT, PDF, PNG, JPG and JPEG. Maximum size: 5 MB.

## Notes and security
- The CloudFormation template installs the live Flask app on EC2 using UserData. The `application/` files are reference copies for readability and local development.
- EC2 needs outbound internet access during first boot to install packages.
- Never commit AWS access keys, secret keys, passwords, `.env` files or private account details.
- The demo Flask secret key is not production-grade. Use a managed secret, HTTPS, stronger content validation and malware scanning before production use.
- Empty the S3 bucket before deleting the stack if CloudFormation cannot remove a non-empty bucket.
- AWS resources can incur charges. Delete the stack when finished and check that resources are removed.
## 📸 Project Screenshots

### 1. CloudFormation Stack
![CloudFormation Stack](screenshots/01-cloudformation-stack.png)

### 2. EC2 Instance
![EC2 Instance](screenshots/02-ec2-instance.png)

### 3. S3 Uploaded Files
![S3 Uploaded Files](screenshots/03-s3-uploaded-files.png)

### 4. AWS Lambda Function
![Lambda Function](screenshots/04-lambda-function.png)

### 5. SNS Email Notification
![SNS Email Notification](screenshots/05-sns-email-confirmation.png)

### 6. Flask Web Application
![Web Application](screenshots/06-web-application.png)


## Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit - AWS S3 Lambda SNS file upload"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/aws-s3-file-upload-lambda-sns.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username.
