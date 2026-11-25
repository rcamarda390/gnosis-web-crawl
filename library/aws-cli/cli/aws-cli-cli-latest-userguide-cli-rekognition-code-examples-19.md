---
title: "Amazon Rekognition examples using AWS CLI: list-faces (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: list-faces (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-18.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-20.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: list-faces (cont. 2).

## list-faces (cont. 2)

For more information, see [Listing Faces in a Collection](https://docs.aws.amazon.com/rekognition/latest/dg/list-faces-in-collection-procedure.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [ListFaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/list-faces.html) in *AWS CLI Command Reference*.

## list-stream-processors

<a name="rekognition_ListStreamProcessors_cli_topic"></a>

The following code example shows how to use list-stream-processors.

AWS CLI
To list the stream processors in your account
The following list-stream-processors example lists the stream processors in your account and the state of each.

```
aws rekognition list-stream-processors
```
Output:

```
{
    "StreamProcessors": [
        {
            "Status": "STOPPED",
            "Name": "my-stream-processor"
        }
    ]
}
```
For more information, see [Working with Streaming Videos](https://docs.aws.amazon.com/rekognition/latest/dg/streaming-video.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [ListStreamProcessors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/list-stream-processors.html) in *AWS CLI Command Reference*.

## recognize-celebrities

<a name="rekognition_RecognizeCelebrities_cli_topic"></a>

The following code example shows how to use recognize-celebrities.

For more information, see [Recognizing celebrities in an image](https://docs.aws.amazon.com/rekognition/latest/dg/celebrities-procedure-image.html).

AWS CLI
To recognize celebrities in an image
The following recognize-celebrities example recognizes celebrities in the specified image stored in an Amazon S3 bucket.

```
aws rekognition recognize-celebrities \
    --image {{"S3Object={Bucket=MyImageS3Bucket,Name=moviestars.jpg}"}}
```
Output:
