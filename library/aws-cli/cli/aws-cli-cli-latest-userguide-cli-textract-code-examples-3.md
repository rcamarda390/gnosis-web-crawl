---
title: "Amazon Textract examples using AWS CLI: detect-document-text (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Textract examples using AWS CLI: detect-document-text (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-textract-code-examples-4.md
---

# Amazon Textract examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_textract_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Textract examples using AWS CLI: detect-document-text (cont. 2).

## detect-document-text (cont. 2)

For more information, see [Detecting Document Text with Amazon Textract](https://docs.aws.amazon.com/textract/latest/dg/detecting-document-text.html) in the *Amazon Textract Developer Guide*.
+  For API details, see [DetectDocumentText](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/textract/detect-document-text.html) in *AWS CLI Command Reference*.

## get-document-analysis

<a name="textract_GetDocumentAnalysis_cli_topic"></a>

The following code example shows how to use get-document-analysis.

AWS CLI
To get the results of asynchronous text analysis of a multi-page document
The following get-document-analysis example shows how to get the results of asynchronous text analysis of a multi-page document.

```
aws textract get-document-analysis \
    --job-id {{df7cf32ebbd2a5de113535fcf4d921926a701b09b4e7d089f3aebadb41e0712b}} \
    --max-results {{1000}}
```
Output:

## get-document-analysis (cont. 1)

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
    "NextToken": "cY1W3eTFvoB0cH7YrKVudI4Gb0H8J0xAYLo8xI/JunCIPWCthaKQ+07n/ElyutsSy0+1VOImoTRmP1zw4P0RFtaeV9Bzhnfedpx1YqwB4xaGDA==",
    "DocumentMetadata": {
        "Pages": 1
    },
    "JobStatus": "SUCCEEDED"
}
```
For more information, see [Processing Documents Asynchronously](https://docs.aws.amazon.com/textract/latest/dg/async.html) in the *Amazon Textract Developer Guide*.
+  For API details, see [GetDocumentAnalysis](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/textract/get-document-analysis.html) in *AWS CLI Command Reference*.

## get-document-text-detection

<a name="textract_GetDocumentTextDetection_cli_topic"></a>

The following code example shows how to use get-document-text-detection.

AWS CLI
To get the results of asynchronous text detection in a multi-page document
The following get-document-text-detection example shows how to get the results of asynchronous text detection in a multi-page document.

```
aws textract get-document-text-detection \
    --job-id {{57849a3dc627d4df74123dca269d69f7b89329c870c65bb16c9fd63409d200b9}} \
    --max-results {{1000}}
```
Output:
