---
title: "Amazon Rekognition examples using AWS CLI: create-collection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: create-collection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-3.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: create-collection.

## create-collection

<a name="rekognition_CreateCollection_cli_topic"></a>

The following code example shows how to use create-collection.

For more information, see [Creating a collection](https://docs.aws.amazon.com/rekognition/latest/dg/create-collection-procedure.html).

AWS CLI
To create a collection
The following create-collection example creates a collection with the specified name.

```
aws rekognition create-collection \
    --collection-id {{"MyCollection"}}
```
Output:

```
{
    "CollectionArn": "aws:rekognition:us-west-2:123456789012:collection/MyCollection",
    "FaceModelVersion": "4.0",
    "StatusCode": 200
}
```
For more information, see [Creating a Collection](https://docs.aws.amazon.com/rekognition/latest/dg/create-collection-procedure.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [CreateCollection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/create-collection.html) in *AWS CLI Command Reference*.

## create-stream-processor

<a name="rekognition_CreateStreamProcessor_cli_topic"></a>

The following code example shows how to use create-stream-processor.

AWS CLI
To create a new stream processor
The following create-stream-processor example creates a new stream processor with the specified configuration.

```
aws rekognition create-stream-processor \
    --name {{my-stream-processor}} \
    --input '{{{"KinesisVideoStream":{"Arn":"arn:aws:kinesisvideo:us-west-2:123456789012:stream/macwebcam/1530559711205"}}}}' \
    --stream-processor-output '{{{"KinesisDataStream":{"Arn":"arn:aws:kinesis:us-west-2:123456789012:stream/AmazonRekognitionRekStream"}}}}' \
    --role-arn {{arn:aws:iam::123456789012:role/AmazonRekognitionDetect}} \
    --settings '{{{"FaceSearch":{"CollectionId":"MyCollection","FaceMatchThreshold":85.5}}}}'
```
Output:

```
{
    "StreamProcessorArn": "arn:aws:rekognition:us-west-2:123456789012:streamprocessor/my-stream-processor"
}
```
For more information, see [Working with Streaming Videos](https://docs.aws.amazon.com/rekognition/latest/dg/streaming-video.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [CreateStreamProcessor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/create-stream-processor.html) in *AWS CLI Command Reference*.

## delete-collection

<a name="rekognition_DeleteCollection_cli_topic"></a>

The following code example shows how to use delete-collection.

For more information, see [Deleting a collection](https://docs.aws.amazon.com/rekognition/latest/dg/delete-collection-procedure.html).

AWS CLI
To delete a collection
The following delete-collection example deletes the specified collection.

```
aws rekognition delete-collection \
    --collection-id {{MyCollection}}
```
Output:

```
{
    "StatusCode": 200
}
```
For more information, see [Deleting a Collection](https://docs.aws.amazon.com/rekognition/latest/dg/delete-collection-procedure.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [DeleteCollection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/delete-collection.html) in *AWS CLI Command Reference*.

## delete-faces

<a name="rekognition_DeleteFaces_cli_topic"></a>

The following code example shows how to use delete-faces.

For more information, see [Deleting faces from a collection](https://docs.aws.amazon.com/rekognition/latest/dg/delete-faces-procedure.html).

AWS CLI
To delete faces from a collection
The following delete-faces example deletes the specified face from a collection.

```
aws rekognition delete-faces \
    --collection-id {{MyCollection}} \
    --face-ids '{{["a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"]}}'
```
Output:

```
{
    "DeletedFaces": [
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
    ]
}
```
For more information, see [Deleting Faces from a Collection](https://docs.aws.amazon.com/rekognition/latest/dg/delete-faces-procedure.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [DeleteFaces](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/delete-faces.html) in *AWS CLI Command Reference*.
