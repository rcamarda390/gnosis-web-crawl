---
title: "Amazon Textract examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Textract examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples-2.md
---

# Amazon Textract examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Textract examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Textract.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## analyze-document

<a name="textract_AnalyzeDocument_cli_topic"></a>

The following code example shows how to use analyze-document.

AWS CLI
To analyze text in a document
The following analyze-document example shows how to analyze text in a document.
For Linux and macOS, use the following command.

```
aws textract analyze-document \
    --document '{{{"S3Object":{"Bucket":"amzn-s3-demo-bucket","Name":"document"}}}}' \
    --feature-types '{{["TABLES","FORMS"]}}'
```
For Windows, use the following command.

```
aws textract analyze-document \
    --document "{\"S3Object\":{\"Bucket\":\"amzn-s3-demo-bucket\",\"Name\":\"document\"}}" \
    --feature-types "[\"TABLES\",\"FORMS\"]"
```
Output:

## analyze-document (cont. 1)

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
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
        }
    ],
    "DocumentMetadata": {
        "Pages": 1
    }
}
```
For more information, see [Analyzing Document Text with Amazon Textract](https://docs.aws.amazon.com/textract/latest/dg/analyzing-document-text.html) in the *Amazon Textract Developer Guide*.
+  For API details, see [AnalyzeDocument](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/textract/analyze-document.html) in *AWS CLI Command Reference*.

## detect-document-text

<a name="textract_DetectDocumentText_cli_topic"></a>

The following code example shows how to use detect-document-text.

AWS CLI
To detect text in a document
The following detect-document-text example shows how to detect text in a document.
For Linux and macOS, use the following command.

```
aws textract detect-document-text \
    --document '{{{"S3Object":{"Bucket":"amzn-s3-demo-bucket","Name":"document"}}}}'
```
For Windows, use the following command.

```
aws textract detect-document-text \
    --document "{\"S3Object\":{\"Bucket\":\"amzn-s3-demo-bucket\",\"Name\":\"document\"}}"
```
Output:
