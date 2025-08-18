# ✍️ Blog Generation Service (AWS Lambda + Bedrock + S3)

> 🚀 A serverless application that generates AI-powered blog articles using **Amazon Bedrock (Meta Llama 3.2 3B Instruct)** and stores them in **Amazon S3**. Deployed as an AWS Lambda function with IAM-secured access, ready for integration into websites or pipelines.

---

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python\&logoColor=white)
![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?logo=awslambda\&logoColor=white)
![Amazon Bedrock](https://img.shields.io/badge/Amazon-Bedrock-527FFF?logo=amazonaws\&logoColor=white)
![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?logo=amazons3\&logoColor=white)
![Boto3](https://img.shields.io/badge/Boto3-SDK-FF9900?logo=python\&logoColor=white)

---

## ✅ Features

* **Serverless**: Blog text generated via Lambda, no servers to manage
* **AI-powered content**: Uses Bedrock’s `meta.llama3-2-3b-instruct-v1:0` model
* **S3 integration**: Saves blog output to a versioned S3 bucket (`blog-gen-bedrock-dev-artifacts`)
* **IAM-secured**: Granular role permissions for Bedrock + S3 access
* **Configurable prompts**: Customize prompt text for different blog topics
* **Pay-per-use**: No infrastructure cost outside Lambda/Bedrock invocation

---

## 📂 Project Structure

```text
blog-generation/
├── aws_layers/                 # Lambda layer (boto3, dependencies)
│   └── boto3-layer.zip
├── lambda_function.py          # Main handler: invokes Bedrock, saves to S3
├── requirements.txt            # Dependencies for layer/package
├── config/                     # Config files for bucket/prefix (optional)
├── .env                        # Local dev credentials (do not commit)
└── README.md                   # This file
```

---

## 🔁 Data Flow

```text
Lambda Function
     │  (prompt)
     ▼
Amazon Bedrock (Llama 3.2 3B Instruct)
     │  (generated blog text)
     ▼
Amazon S3 (blog-gen-bedrock-dev-artifacts/blog-output/<timestamp>.txt)
```

---

## ⚙️ Configuration

1. **S3 Bucket**:
   Create `blog-gen-bedrock-dev-artifacts` in your AWS account.
   Add a folder `blog-output/` inside it.

2. **IAM Role (Lambda Execution Role)**:
   Attach a policy like:

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": ["bedrock:InvokeModel"],
         "Resource": "arn:aws:bedrock:us-east-1::foundation-model/meta.llama3-2-3b-instruct-v1:0"
       },
       {
         "Effect": "Allow",
         "Action": ["s3:PutObject", "s3:ListBucket"],
         "Resource": [
           "arn:aws:s3:::blog-gen-bedrock-dev-artifacts",
           "arn:aws:s3:::blog-gen-bedrock-dev-artifacts/blog-output/*"
         ]
       }
     ]
   }
   ```

3. **Environment variables** (Lambda console):

   ```env
   S3_BUCKET=blog-gen-bedrock-dev-artifacts
   S3_PREFIX=blog-output/
   ```

---

## 🚀 Deploy & Run

### 1) Package & Upload Layer (boto3 if newer than default)

```bash
cd aws_layers
tar -a -c -f boto3-layer.zip python
aws lambda publish-layer-version --layer-name boto3-layer --zip-file fileb://boto3-layer.zip
```

### 2) Deploy Lambda

* Upload `lambda_function.py` in AWS Lambda console
* Attach the execution role with Bedrock + S3 permissions
* Add environment variables

### 3) Test Invocation

```json
{
  "prompt": "Write a blog about the future of AI in finance"
}
```

Result:
Blog text generated → stored in S3 at `blog-output/<timestamp>.txt`.

---

## 📊 Example Log Events (CloudWatch)

```text
START RequestId: ...
Error when saving the blog to S3: AccessDenied
...
REPORT RequestId: ... Duration: 7136 ms
```

Once IAM permissions are fixed:

```text
START RequestId: ...
Generated blog with 950 words
Saved to s3://blog-gen-bedrock-dev-artifacts/blog-output/201559.txt
END RequestId: ...
```

---

## 🛠️ Troubleshooting

**❌ AccessDenied on S3**
→ Ensure your Lambda role has `s3:PutObject` to `blog-output/*`

**❌ ValidationException: on-demand not supported**
→ Some models require an **Inference Profile ARN**. Replace model ID with the correct profile if needed.

**❌ Empty zip layer**
→ Ensure `python/` folder exists inside `aws_layers/` before running `tar`.

---

## 🔐 Security Notes

* Never commit real AWS credentials
* Restrict S3 bucket access to least privilege
* Rotate IAM roles/keys regularly
* For production, consider VPC endpoints for Bedrock + S3

---

## 📄 License

MIT (or add your own in `LICENSE`)

---

## 👨‍💻 Author

**Gokul Krishna N V**
Machine Learning Engineer — UK 🇬🇧
[GitHub](https://github.com/megokul) • [LinkedIn](https://www.linkedin.com/in/nv-gokul-krishna)

---

⚡ This gives you a professional README aligned with **AWS Bedrock blog generator**.
