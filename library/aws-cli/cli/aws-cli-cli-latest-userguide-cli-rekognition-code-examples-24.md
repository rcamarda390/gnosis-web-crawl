---
title: "Amazon Rekognition examples using AWS CLI: start-label-detection"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: start-label-detection."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-23.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: start-label-detection.

## start-label-detection

<a name="rekognition_StartLabelDetection_cli_topic"></a>

The following code example shows how to use start-label-detection.

AWS CLI
To detect objects and scenes in a video
The following start-label-detection example starts a job to detect objects and scenes in the specified video file stored in an Amazon S3 bucket.

```
aws rekognition start-label-detection \
    --video {{"S3Object={Bucket=MyVideoS3Bucket,Name=MyVideoFile.mpg}"}}
```
Output:

```
{
    "JobId": "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
}
```
For more information, see [Detecting Labels in a Video](https://docs.aws.amazon.com/rekognition/latest/dg/labels-detecting-labels-video.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StartLabelDetection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/start-label-detection.html) in *AWS CLI Command Reference*.

## start-person-tracking

<a name="rekognition_StartPersonTracking_cli_topic"></a>

The following code example shows how to use start-person-tracking.

AWS CLI
To start the pathing of people in a stored video
The following start-person-tracking example starts a job to track the paths that people take in the specified video file stored in an Amazon S3 bucket.

```
aws rekognition start-person-tracking \
    --video {{"S3Object={Bucket=MyVideoS3Bucket,Name=MyVideoFile.mpg}"}}
```
Output:

```
{
    "JobId": "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
}
```
For more information, see [People Pathing](https://docs.aws.amazon.com/rekognition/latest/dg/persons.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StartPersonTracking](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/start-person-tracking.html) in *AWS CLI Command Reference*.

## start-stream-processor

<a name="rekognition_StartStreamProcessor_cli_topic"></a>

The following code example shows how to use start-stream-processor.

AWS CLI
To start a stream processor
The following start-stream-processor example starts the specified video stream processor.

```
aws rekognition start-stream-processor \
    --name {{my-stream-processor}}
```
This command produces no output.
For more information, see [Working with Streaming Videos](https://docs.aws.amazon.com/rekognition/latest/dg/streaming-video.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StartStreamProcessor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/start-stream-processor.html) in *AWS CLI Command Reference*.

## stop-stream-processor

<a name="rekognition_StopStreamProcessor_cli_topic"></a>

The following code example shows how to use stop-stream-processor.

AWS CLI
To stop a running stream processor
The following stop-stream-processor example stops the specified running stream processor.

```
aws rekognition stop-stream-processor \
    --name {{my-stream-processor}}
```
This command produces no output.
For more information, see [Working with Streaming Videos](https://docs.aws.amazon.com/rekognition/latest/dg/streaming-video.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StopStreamProcessor](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/stop-stream-processor.html) in *AWS CLI Command Reference*.
