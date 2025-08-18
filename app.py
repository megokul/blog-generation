import json
from datetime import datetime

import boto3
import botocore.config
from botocore.exceptions import ClientError

BEDROCK_REGION = "us-east-1"

# Use the INFERENCE PROFILE ID (note the leading "us.")
MODEL_ID = "us.meta.llama3-2-3b-instruct-v1:0"

def _bedrock_client():
    return boto3.client(
        "bedrock-runtime",
        region_name=BEDROCK_REGION,
        config=botocore.config.Config(read_timeout=300, retries={"max_attempts": 3}),
    )

def blog_generate_using_bedrock(blogtopic: str) -> str:
    user_prompt = (
        f"Write a ~200-word, friendly blog post on the topic: {blogtopic}. "
        "Use 1–2 short paragraphs, avoid bullet points and headings, and keep it concise."
    )

    messages = [{"role": "user", "content": [{"text": user_prompt}]}]
    inference_config = {"maxTokens": 700, "temperature": 0.5, "topP": 0.9}

    try:
        client = _bedrock_client()
        resp = client.converse(
            modelId=MODEL_ID,          # <-- inference profile id here
            messages=messages,
            inferenceConfig=inference_config,
        )
        return resp["output"]["message"]["content"][0]["text"]
    except (ClientError, Exception) as e:
        print(f"Error generating the blog: {e}")
        return ""

def save_blog_details_s3(s3_key: str, s3_bucket: str, text: str) -> None:
    s3 = boto3.client("s3")
    try:
        s3.put_object(Bucket=s3_bucket, Key=s3_key, Body=text.encode("utf-8"))
        print(f"Blog saved to s3://{s3_bucket}/{s3_key}")
    except Exception as e:
        print(f"Error when saving the blog to S3: {e}")

def _get_blog_topic_from_event(event: dict) -> str | None:
    if not event:
        return None
    if isinstance(event, dict) and "body" in event and isinstance(event["body"], str):
        try:
            body = json.loads(event["body"])
            return body.get("blog_topic")
        except Exception:
            return None
    return event.get("blog_topic")

def lambda_handler(event, context):
    blogtopic = _get_blog_topic_from_event(event)
    if not blogtopic:
        return {"statusCode": 400, "body": json.dumps({"message": "Missing 'blog_topic' in request."})}

    generated = blog_generate_using_bedrock(blogtopic)
    if generated:
        current_time = datetime.now().strftime("%H%M%S")
        s3_key = f"blog-output/{current_time}.txt"
        s3_bucket = "blog-gen-bedrock-dev-artifacts"
        save_blog_details_s3(s3_key, s3_bucket, generated)
        return {"statusCode": 200, "body": json.dumps({"message": "Blog Generation is completed", "bucket": s3_bucket, "s3_key": s3_key})}

    return {"statusCode": 502, "body": json.dumps({"message": "Blog generation failed"})}
