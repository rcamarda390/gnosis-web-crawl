---
title: "Amazon Rekognition examples using AWS CLI: recognize-celebrities (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: recognize-celebrities (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-20.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-22.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: recognize-celebrities (cont. 2).

## recognize-celebrities (cont. 2)

For more information, see [Recognizing Celebrities in an Image](https://docs.aws.amazon.com/rekognition/latest/dg/celebrities-procedure-image.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [RecognizeCelebrities](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/recognize-celebrities.html) in *AWS CLI Command Reference*.

## search-faces-by-image

<a name="rekognition_SearchFacesByImage_cli_topic"></a>

The following code example shows how to use search-faces-by-image.

For more information, see [Searching for a face (image)](https://docs.aws.amazon.com/rekognition/latest/dg/search-face-with-image-procedure.html).

AWS CLI
To search for faces in a collection that match the largest face in an image.
The following search-faces-by-image example searches for faces in a collection that match the largest face in the specified image.

```
aws rekognition search-faces-by-image \
    --image '{{{"S3Object":{"Bucket":"amzn-s3-demo-bucket","Name":"ExamplePerson.jpg"}}}}' \
    --collection-id {{MyFaceImageCollection}}
```
Output:

## search-faces-by-image (cont. 1)

```
{
    "SearchedFaceBoundingBox": {
        "Width": 0.18562500178813934,
        "Top": 0.1618015021085739,
        "Left": 0.5575000047683716,
        "Height": 0.24770642817020416
    },
    "SearchedFaceConfidence": 99.993408203125,
    "FaceMatches": [
        {
            "Face": {
                "BoundingBox": {
                    "Width": 0.18562500178813934,
                    "Top": 0.1618019938468933,
                    "Left": 0.5575000047683716,
                    "Height": 0.24770599603652954
                },
                "FaceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "ExternalImageId": "example-image.jpg",
                "Confidence": 99.99340057373047,
                "ImageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
            },
            "Similarity": 99.97913360595703
        },
        {
            "Face": {
                "BoundingBox": {
                    "Width": 0.18562500178813934,
                    "Top": 0.1618019938468933,
                    "Left": 0.5575000047683716,
                    "Height": 0.24770599603652954
                },
                "FaceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                "ExternalImageId": "image3.jpg",
                "Confidence": 99.99340057373047,
                "ImageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
            },
            "Similarity": 99.97913360595703
        },
        {
            "Face": {
                "BoundingBox": {
                    "Width": 0.41499999165534973,
                    "Top": 0.09187500178813934,
                    "Left": 0.28083300590515137,
                    "Height": 0.3112500011920929
                },
                "FaceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
                "ExternalImageId": "image2.jpg",
                "Confidence": 99.99769592285156,
                "ImageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE66666"
            },
            "Similarity": 99.18069458007812
        },
        {
            "Face": {
                "BoundingBox": {
                    "Width": 0.48166701197624207,
                    "Top": 0.20999999344348907,
                    "Left": 0.21250000596046448,
                    "Height": 0.36125001311302185
                },
                "FaceId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE77777",
                "ExternalImageId": "image1.jpg",
                "Confidence": 99.99949645996094,
                "ImageId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE88888"
            },
            "Similarity": 98.66607666015625
        }
    ],
    "FaceModelVersion": "3.0"
}
```
