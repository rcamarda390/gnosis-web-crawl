---
title: "Amazon Rekognition examples using AWS CLI: get-person-tracking"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: get-person-tracking."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-17.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: get-person-tracking.

## get-person-tracking

<a name="rekognition_GetPersonTracking_cli_topic"></a>

The following code example shows how to use get-person-tracking.

AWS CLI
To get the results of a people pathing operation
The following get-person-tracking example displays the results of a people pathing operation that you started previously by calling start-person-tracking.

```
aws rekognition get-person-tracking  \
    --job-id {{1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef}}
```
Output:

```
{
    "Persons": [
        {
            "Timestamp": 500,
            "Person": {
                "BoundingBox": {
                    "Width": 0.4151041805744171,
                    "Top": 0.07870370149612427,
                    "Left": 0.0,
                    "Height": 0.9212962985038757
                },
                "Index": 0
            }
        },
        {
            "Timestamp": 567,
            "Person": {
                "BoundingBox": {
                    "Width": 0.4755208194255829,
                    "Top": 0.07777778059244156,
                    "Left": 0.0,
                    "Height": 0.9194444417953491
                },
                "Index": 0
            }
        }
    ],
    "NextToken": "D/vRIYNyhG79ugdta3f+8cRg9oSRo+HigGOuxRiYpTn0ExnqTi1CJektVAc4HrAXDv25eHYk",
    "JobStatus": "SUCCEEDED",
    "VideoMetadata": {
        "Format": "QuickTime / MOV",
        "FrameRate": 29.970617294311523,
        "Codec": "h264",
        "DurationMillis": 6806,
        "FrameHeight": 1080,
        "FrameWidth": 1920
    }
}
```
For more information, see [People Pathing](https://docs.aws.amazon.com/rekognition/latest/dg/persons.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [GetPersonTracking](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/get-person-tracking.html) in *AWS CLI Command Reference*.

## index-faces

<a name="rekognition_IndexFaces_cli_topic"></a>

The following code example shows how to use index-faces.

For more information, see [Adding faces to a collection](https://docs.aws.amazon.com/rekognition/latest/dg/add-faces-to-collection-procedure.html).

AWS CLI
To add faces to a collection
The following index-faces example adds the faces found in an image to the specified collection.

```
aws rekognition index-faces \
    --image '{{{"S3Object":{"Bucket":"MyVideoS3Bucket","Name":"MyPicture.jpg"}}}}' \
    --collection-id {{MyCollection}} \
    --max-faces {{1}} \
    --quality-filter {{"AUTO"}} \
    --detection-attributes {{"ALL"}} \
    --external-image-id {{"MyPicture.jpg"}}
```
Output:
