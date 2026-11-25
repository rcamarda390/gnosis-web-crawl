---
title: "Amazon Rekognition examples using AWS CLI: detect-text (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: detect-text (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-10.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: detect-text (cont. 2).

## detect-text (cont. 2)

For more information, see [Detecting text in an image](https://docs.aws.amazon.com/rekognition/latest/dg/text-detecting-text-procedure.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [DetectText](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/detect-text.html) in *AWS CLI Command Reference*.

## get-celebrity-info

<a name="rekognition_GetCelebrityInfo_cli_topic"></a>

The following code example shows how to use get-celebrity-info.

AWS CLI
To get information about a celebrity
The following get-celebrity-info example displays information about the specified celebrity. The id parameter comes from a previous call to recognize-celebrities.

```
aws rekognition get-celebrity-info \
    --id {{nnnnnnn}}
```
Output:

```
{
    "Name": "Celeb A",
    "Urls": [
        "www.imdb.com/name/aaaaaaaaa"
    ]
}
```
For more information, see [Getting Information About a Celebrity](https://docs.aws.amazon.com/rekognition/latest/dg/get-celebrity-info-procedure.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [GetCelebrityInfo](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/get-celebrity-info.html) in *AWS CLI Command Reference*.

## get-celebrity-recognition

<a name="rekognition_GetCelebrityRecognition_cli_topic"></a>

The following code example shows how to use get-celebrity-recognition.

AWS CLI
To get the results of a celebrity recognition operation
The following get-celebrity-recognition example displays the results of a celebrity recognition operation that you started previously by calling start-celebrity-recognition.

```
aws rekognition get-celebrity-recognition  \
    --job-id {{1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef}}
```
Output:
