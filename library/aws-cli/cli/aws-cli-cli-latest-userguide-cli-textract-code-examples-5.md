---
title: "Amazon Textract examples using AWS CLI: start-document-text-detection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Textract examples using AWS CLI: start-document-text-detection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples-4.md
---

# Amazon Textract examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Textract examples using AWS CLI: start-document-text-detection.

## start-document-text-detection

<a name="textract_StartDocumentTextDetection_cli_topic"></a>

The following code example shows how to use start-document-text-detection.

AWS CLI
To start detecting text in a multi-page document
The following start-document-text-detection example shows how to start asynchronous detection of text in a multi-page document.
For Linux and macOS, use the following command.

```
aws textract start-document-text-detection \
    --document-location '{{{"S3Object":{"Bucket":"amzn-s3-demo-bucket","Name":"document"}}}}' \
    --notification-channel {{"SNSTopicArn=arn:aws:sns:us-west-2:123456789012:AmazonTextractTopic,RoleArn=arn:aws:iam::123456789012:role/TextractRole"}}
```
For Windows, use the following command.

```
aws textract start-document-text-detection \
    --document-location "{\"S3Object\":{\"Bucket\":\"amzn-s3-demo-bucket\",\"Name\":\"document\"}}" \
    --notification-channel {{"SNSTopicArn=arn:aws:sns:us-west-2:123456789012:AmazonTextractTopic,RoleArn=arn:aws:iam::123456789012:role/TextractRole"}}
```
Output:

```
{
    "JobId": "57849a3dc627d4df74123dca269d69f7b89329c870c65bb16c9fd63409d200b9"
}
```
For more information, see [Processing Documents Asynchronously](https://docs.aws.amazon.com/textract/latest/dg/async.html) in the *Amazon Textract Developer Guide*.
+  For API details, see [StartDocumentTextDetection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/textract/start-document-text-detection.html) in *AWS CLI Command Reference*.
