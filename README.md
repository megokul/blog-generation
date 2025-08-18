# 📑 Blog Generation with AWS Lambda + Bedrock + S3

> 🚀 A serverless application that generates AI‑powered blog posts using **Amazon Bedrock models**, runs on **AWS Lambda**, and stores results in **Amazon S3**, all exposed securely via **API Gateway**.

---

![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?logo=awslambda\&logoColor=white)
![Amazon Bedrock](https://img.shields.io/badge/Amazon-Bedrock-232F3E?logo=amazonaws\&logoColor=white)
![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?logo=amazons3\&logoColor=white)
![API Gateway](https://img.shields.io/badge/AWS-API_Gateway-FF4F8B?logo=amazonapigateway\&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python\&logoColor=white)

---

## ✅ Features

* **AI Blog Generation**: Uses Amazon Bedrock foundation models (e.g., Llama, Claude) to generate text.
* **Serverless Compute**: Lambda handles all orchestration with minimal infra overhead.
* **Persistent Storage**: Saves generated blogs into **S3 buckets**.
* **API Gateway Integration**: Public HTTPS endpoint to trigger blog generation.
* **IAM‑based Security**: Fine‑grained roles for Bedrock access and S3 writes.

---

## 📂 Project Structure

```text
blog-generation/
├── lambda_function.py        # Main Lambda handler (invokes Bedrock + saves to S3)
├── layers/                   # Lambda layers (e.g., boto3, custom deps)
│   └── boto3-layer.zip
├── template.yaml             # (Optional) SAM/CloudFormation template
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

## 🔁 Data Flow

```text
Client Request (API Gateway HTTPS POST)
           │
           ▼
     Lambda Function
   (calls Bedrock model)
           │
           ▼
       S3 Bucket
   (stores generated blog)
           │
           ▼
API Gateway returns JSON → { status, s3_uri }
```

---

## 🔗 API Gateway Integration

This project exposes the Lambda function via **Amazon API Gateway**, allowing external clients to invoke the blog generator securely.

### Setup

* **Gateway Type**: REST API (proxy integration)
* **Endpoint**: `POST /generate-blog`
* **Integration**: Lambda proxy → forwards request body to the Lambda handler
* **Authentication Options**:

  * IAM authorization
  * Cognito user pools
  * API keys

### Example Invocation

```bash
curl -X POST https://<api-id>.execute-api.<region>.amazonaws.com/prod/generate-blog \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI in Finance"}'
```

**Response:**

```json
{
  "status": "success",
  "s3_uri": "s3://blog-gen-bedrock-dev-artifacts/blog-output/20250818.txt"
}
```

---

## ⚙️ Configuration

* **Lambda Role Policies**:

  * `bedrock:InvokeModel` → to call chosen Bedrock model
  * `s3:PutObject` → to write generated blogs into bucket
* **Environment Variables**:

  * `BEDROCK_MODEL_ID` = `meta.llama3-2-3b-instruct-v1:0` (or chosen model)
  * `S3_BUCKET` = `blog-gen-bedrock-dev-artifacts`
  * `S3_PREFIX` = `blog-output/`

---

## 🚀 Deployment

### 1) Package Layer (e.g., boto3)

```bash
cd aws_layers
zip -r boto3-layer.zip python/
```

Upload to Lambda → Layers.

### 2) Deploy Lambda

* Upload `lambda_function.py` (or via SAM/CDK).
* Attach execution role with Bedrock + S3 permissions.

### 3) Connect API Gateway

* Create **REST API** → resource `/generate-blog` → method `POST` → integrate with Lambda.
* Deploy stage (`prod`).

---

## 🧰 Troubleshooting

* **`AccessDenied` on Bedrock** → Ensure Lambda role has `bedrock:InvokeModel` for the correct model ID.
* **`s3:PutObject` denied** → Add `s3:PutObject` for target bucket/prefix in IAM role.
* **ValidationException** → Some models require an **inference profile ARN** instead of direct `modelId`. Update code accordingly.
* **Empty ZIP on Windows** → Run `zip -r boto3-layer.zip python/` instead of `tar`.

---

## 📄 License

Add a license of your choice (e.g., MIT) in `LICENSE`.

---

## 👨‍💻 Author

**Gokul Krishna N V**
Machine Learning Engineer — UK 🇬🇧
[GitHub](https://github.com/megokul) • [LinkedIn](https://www.linkedin.com/in/nv-gokul-krishna)

---

### What you get out of the box

* Bedrock‑powered blog generation
* Lambda + API Gateway serverless workflow
* Secure blog storage in S3
* Minimal, extensible architecture
