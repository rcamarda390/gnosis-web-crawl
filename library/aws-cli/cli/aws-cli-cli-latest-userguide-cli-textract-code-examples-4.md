---
title: "Amazon Textract examples using AWS CLI: get-document-text-detection (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Textract examples using AWS CLI: get-document-text-detection (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples-5.md
---

# Amazon Textract examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Textract examples using AWS CLI: get-document-text-detection (cont. 1).

## get-document-text-detection (cont. 1)

```
{
    "Blocks": [
        {
            "Geometry": {
                "BoundingBox": {
                    "Width": 1.0,
                    "Top": 0.0,
                    "Left": 0.0,
                    "Height": 1.0
                },
                "Polygon": [
                    {
                        "Y": 0.0,
                        "X": 0.0
                    },
                    {
                        "Y": 0.0,
                        "X": 1.0
                    },
                    {
                        "Y": 1.0,
                        "X": 1.0
                    },
                    {
                        "Y": 1.0,
                        "X": 0.0
                    }
                ]
            },
            "Relationships": [
                {
                    "Type": "CHILD",
                    "Ids": [
                        "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                        "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                        "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                    ]
                }
            ],
            "BlockType": "PAGE",
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Page": 1
        }
    ],
    "NextToken": "GcqyoAJuZwujOT35EN4LCI3EUzMtiLq3nKyFFHvU5q1SaIdEBcSty+njNgoWwuMP/muqc96S4o5NzDqehhXvhkodMyVO5OJGyms5lsrCxibWJw==",
    "DocumentMetadata": {
        "Pages": 1
    },
    "JobStatus": "SUCCEEDED"
}
```
For more information, see [Processing Documents Asynchronously](https://docs.aws.amazon.com/textract/latest/dg/async.html) in the *Amazon Textract Developer Guide*.
+  For API details, see [GetDocumentTextDetection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/textract/get-document-text-detection.html) in *AWS CLI Command Reference*.

## start-document-analysis

<a name="textract_StartDocumentAnalysis_cli_topic"></a>

The following code example shows how to use start-document-analysis.

AWS CLI
To start analyzing text in a multi-page document
The following start-document-analysis example shows how to start asynchronous analysis of text in a multi-page document.
For Linux and macOS, use the following command.

```
aws textract start-document-analysis \
    --document-location '{{{"S3Object":{"Bucket":"amzn-s3-demo-bucket","Name":"document"}}}}' \
    --feature-types '{{["TABLES","FORMS"]}}' \
    --notification-channel {{"SNSTopicArn=arn:aws:sns:us-west-2:123456789012:AmazonTextractTopic,RoleArn=arn:aws:iam::123456789012:role/TextractRole"}}
```
For Windows, use the following command.

```
aws textract start-document-analysis \
    --document-location "{\"S3Object\":{\"Bucket\":\"amzn-s3-demo-bucket\",\"Name\":\"document\"}}" \
    --feature-types "[\"TABLES\", \"FORMS\"]" \
    --notification-channel {{"SNSTopicArn=arn:aws:sns:us-west-2:123456789012:AmazonTextractTopic,RoleArn=arn:aws:iam::123456789012:role/TextractRole"}}
```
Output:

```
{
    "JobId": "df7cf32ebbd2a5de113535fcf4d921926a701b09b4e7d089f3aebadb41e0712b"
}
```
For more information, see [Processing Documents Asynchronously](https://docs.aws.amazon.com/textract/latest/dg/async.html) in the *Amazon Textract Developer Guide*.
+  For API details, see [StartDocumentAnalysis](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/textract/start-document-analysis.html) in *AWS CLI Command Reference*.
