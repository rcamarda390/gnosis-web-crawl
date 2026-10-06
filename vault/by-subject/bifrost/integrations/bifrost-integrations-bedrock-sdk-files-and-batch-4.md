---
title: "Files and Batch API: Upload a File (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Upload a File (cont. 2)."
relates_to: ["bifrost-integrations-bedrock-sdk-files-and-batch", "bifrost-integrations-bedrock-sdk-files-and-batch-3", "bifrost-integrations-bedrock-sdk-files-and-batch-5"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Upload a File (cont. 2).

## Upload a File (cont. 2)

  <Tab title="Gemini Provider">
    <Note>
      **No S3 configuration required.** Files are stored in Google Cloud Storage. The bucket/key values are identifiers used by Bifrost for routing.
    </Note>

    ```python theme={null}
    import boto3
    import json
    import time

    def add_gemini_header(request, **kwargs):
        request.headers["x-model-provider"] = "gemini"

    s3_client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    s3_client.meta.events.register("before-send", add_gemini_header)

    # Create JSONL content for Gemini batch format
    def create_gemini_batch_jsonl(model_id: str, num_requests: int = 2) -> str:
        lines = []
        for i in range(num_requests):
            record = {
                "request": {
                    "contents": [
                        {
                            "role": "user",
                            "parts": [
                                {"text": f"Hello, this is test message {i+1}. Say hi back briefly."}
                            ],
                        }
                    ],
                    "generationConfig": {"maxOutputTokens": 100},
                },
                "metadata": {"key": f"request-{i+1}"},
            }
            lines.append(json.dumps(record))
        return "\n".join(lines)

    # Create content
    jsonl_content = create_gemini_batch_jsonl("gemini-1.5-flash")

    # Upload file (bucket/key are routing identifiers, not actual S3 paths)
    response = s3_client.put_object(
        Bucket="gemini-files",
        Key=f"batch_input_{int(time.time())}.jsonl",
        Body=jsonl_content.encode(),
        ContentType="application/jsonl",
    )

    file_id = response.get("ETag", "").strip('"')
    print(f"Uploaded file ID: {file_id}")
    ```
  </Tab>
</Tabs>

## List Files

<Note>
  For **OpenAI** and **Gemini**, use any bucket name as an identifier-files are stored in the provider's native storage and listed by file ID.
</Note>

```python theme={null}
import boto3

def add_provider_header(request, **kwargs):
    request.headers["x-model-provider"] = "bedrock"

s3_client = boto3.client(
    "s3",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock/files",
)
s3_client.meta.events.register("before-send", add_provider_header)

# List files (S3 bucket required for Bedrock only)
s3_bucket = "your-s3-bucket"
response = s3_client.list_objects_v2(
    Bucket=s3_bucket,
    Prefix="bifrost-batch-input/"
)

if "Contents" in response:
    for obj in response["Contents"]:
        print(f"Key: {obj['Key']}")
        print(f"Size: {obj['Size']} bytes")
        print(f"Last Modified: {obj['LastModified']}")
        print("---")
```

## Retrieve File Metadata

```python theme={null}
import boto3

def add_provider_header(request, **kwargs):
    request.headers["x-model-provider"] = "bedrock"

s3_client = boto3.client(
    "s3",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock/files",
)
s3_client.meta.events.register("before-send", add_provider_header)

# Retrieve file metadata (HEAD request)
# For OpenAI/Gemini: use any bucket name, file_id from upload
s3_bucket = "your-s3-bucket"
s3_key = "bifrost-batch-input/batch_input.jsonl"
file_id = "abc123"  # ETag from upload

response = s3_client.head_object(
    Bucket=s3_bucket,
    Key=s3_key,
    IfMatch=file_id
)

print(f"Content Length: {response['ContentLength']} bytes")
print(f"Content Type: {response['ContentType']}")
print(f"ETag (File ID): {response['ETag']}")
```
