---
title: "Amazon Rekognition examples using AWS CLI: start-celebrity-recognition"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Rekognition examples using AWS CLI: start-celebrity-recognition."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-rekognition-code-examples-24.md
---

# Amazon Rekognition examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_rekognition_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Rekognition examples using AWS CLI: start-celebrity-recognition.

## start-celebrity-recognition

<a name="rekognition_StartCelebrityRecognition_cli_topic"></a>

The following code example shows how to use start-celebrity-recognition.

AWS CLI
To start the recognition of celebrities in a stored video
The following start-celebrity-recognition example starts a job to look for celebrities in the specified video file stored in an Amazon S3 bucket.

```
aws rekognition start-celebrity-recognition \
    --video {{"S3Object={Bucket=MyVideoS3Bucket,Name=MyVideoFile.mpg}"}}
```
Output:

```
{
    "JobId": "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
}
```
For more information, see [Recognizing Celebrities in a Stored Video](https://docs.aws.amazon.com/rekognition/latest/dg/celebrities-video-sqs.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StartCelebrityRecognition](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/start-celebrity-recognition.html) in *AWS CLI Command Reference*.

## start-content-moderation

<a name="rekognition_StartContentModeration_cli_topic"></a>

The following code example shows how to use start-content-moderation.

AWS CLI
To start the recognition of unsafe content in a stored video
The following start-content-moderation example starts a job to detect unsafe content in the specified video file stored in an Amazon S3 bucket.

```
aws rekognition start-content-moderation \
    --video {{"S3Object={Bucket=MyVideoS3Bucket,Name=MyVideoFile.mpg}"}}
```
Output:

```
{
    "JobId": "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
}
```
For more information, see [Detecting Unsafe Stored Videos](https://docs.aws.amazon.com/rekognition/latest/dg/procedure-moderate-videos.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StartContentModeration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/start-content-moderation.html) in *AWS CLI Command Reference*.

## start-face-detection

<a name="rekognition_StartFaceDetection_cli_topic"></a>

The following code example shows how to use start-face-detection.

AWS CLI
To detect faces in a video
The following start-face-detection example starts a job to detect faces in the specified video file stored in an Amazon S3 bucket.

```
aws rekognition start-face-detection \
    --video {{"S3Object={Bucket=MyVideoS3Bucket,Name=MyVideoFile.mpg}"}}
```
Output:

```
{
    "JobId": "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
}
```
For more information, see [Detecting Faces in a Stored Video](https://docs.aws.amazon.com/rekognition/latest/dg/faces-sqs-video.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StartFaceDetection](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/start-face-detection.html) in *AWS CLI Command Reference*.

## start-face-search

<a name="rekognition_StartFaceSearch_cli_topic"></a>

The following code example shows how to use start-face-search.

AWS CLI
To search for faces in a collection that match faces detected in a video
The following start-face-search example starts a job to search for faces in a collection that match faces detected in the specified video file in an Amazon S3 bucket.

```
aws rekognition start-face-search \
    --video {{"S3Object={Bucket=MyVideoS3Bucket,Name=MyVideoFile.mpg}"}} \
    --{{collection}}-id collection
```
Output:

```
{
    "JobId": "1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"
}
```
For more information, see [Searching Stored Videos for Faces](https://docs.aws.amazon.com/rekognition/latest/dg/procedure-person-search-videos.html) in the *Amazon Rekognition Developer Guide*.
+  For API details, see [StartFaceSearch](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/rekognition/start-face-search.html) in *AWS CLI Command Reference*.
