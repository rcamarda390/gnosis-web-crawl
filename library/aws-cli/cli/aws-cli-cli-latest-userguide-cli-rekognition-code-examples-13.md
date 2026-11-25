---
title: "Amazon Rekognition examples using AWS CLI: get-face-detection (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: get-face-detection (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-14.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: get-face-detection (cont. 2).

## get-face-detection (cont. 2)

For more information, see [Detecting Faces in a Stored Video](https://docs.aws.amazon.com/rekognition/latest/dg/faces-sqs-video.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [GetFaceDetection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/get-face-detection.html) in *AWS CLI Command Reference*.

## get-face-search

<a name="rekognition_GetFaceSearch_cli_topic"></a>

The following code example shows how to use get-face-search.

AWS CLI
To get the results of a face search operation
The following get-face-search example displays the results of a face search operation that you started previously by calling start-face-search.

```
aws rekognition get-face-search  \
    --job-id {{1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef}}
```
Output:
