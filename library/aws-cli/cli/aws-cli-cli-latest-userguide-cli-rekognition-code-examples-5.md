---
title: "Amazon Rekognition examples using AWS CLI: detect-faces (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: detect-faces (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-6.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: detect-faces (cont. 2).

## detect-faces (cont. 2)

For more information, see [Detecting Faces in an Image](https://docs.aws.amazon.com/rekognition/latest/dg/faces-detect-images.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [DetectFaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/detect-faces.html) in *AWS CLI Command Reference*.

## detect-labels

<a name="rekognition_DetectLabels_cli_topic"></a>

The following code example shows how to use detect-labels.

For more information, see [Detecting labels in an image](https://docs.aws.amazon.com/rekognition/latest/dg/labels-detect-labels-image.html).

AWS CLI
To detect a label in an image
The following detect-labels example detects scenes and objects in an image stored in an Amazon S3 bucket.

```
aws rekognition detect-labels \
    --image '{{{"S3Object":{"Bucket":"amzn-s3-demo-bucket","Name":"image"}}}}'
```
Output:
