---
title: "Amazon Comprehend examples using AWS CLI: start-pii-entities-detection-job (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: start-pii-entities-detection-job (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-50.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-52.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: start-pii-entities-detection-job (cont. 2).

## start-pii-entities-detection-job (cont. 2)

```
{
    "Entities": [
        {
        "BeginOffset": 0,
        "EndOffset": 4,
        "Type": "NAME",
        "Score": 0.999949934606805
        },
        {
        "BeginOffset": 77,
        "EndOffset": 88,
        "Type": "ADDRESS",
        "Score": 0.9999035300466904
        },
        {
        "BeginOffset": 120,
        "EndOffset": 125,
        "Type": "NAME",
        "Score": 0.9998203838716296
        },
        {
        "BeginOffset": 129,
        "EndOffset": 144,
        "Type": "EMAIL",
        "Score": 0.9998313473105228
        }
    ],
    "File": "SampleText3.txt",
    "Line": 0
}
```
For more information, see [Async analysis for Amazon Comprehend insights](https://docs.aws.amazon.com/comprehend/latest/dg/api-async-insights.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [StartPiiEntitiesDetectionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/start-pii-entities-detection-job.html) in *AWS CLI Command Reference*.

## start-sentiment-detection-job

<a name="comprehend_StartSentimentDetectionJob_cli_topic"></a>

The following code example shows how to use start-sentiment-detection-job.

AWS CLI
To start an asynchronous sentiment analysis job
The following start-sentiment-detection-job example starts an asynchronous sentiment analysis detection job for all files located at the address specified by the --input-data-config tag. The S3 bucket folder in this example contains SampleMovieReview1.txt, SampleMovieReview2.txt, and SampleMovieReview3.txt. When the job is complete, the folder, output, is placed at the location specified by the --output-data-config tag. The folder contains the file, output.txt, which contains the prevailing sentiments for each text file and the pre-trained model's confidence score for each prediction. The Json output is printed on one line per file, but is formatted here for readability.

```
aws comprehend start-sentiment-detection-job \
    --job-name {{example-sentiment-detection-job}} \
    --language-code {{en}} \
    --input-data-config {{"S3Uri=s3://amzn-s3-demo-bucket1/MovieData"}} \
    --output-data-config {{"S3Uri=s3://amzn-s3-demo-bucket2/testfolder/"}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/service-role/AmazonComprehendServiceRole-example-role}}
```
Contents of SampleMovieReview1.txt:

```
"The film, AnyMovie2, is fairly predictable and just okay."
```
Contents of SampleMovieReview2.txt:

```
"AnyMovie2 is the essential sci-fi film that I grew up watching when I was a kid. I highly recommend this movie."
```
Contents of SampleMovieReview3.txt:

```
"Don't get fooled by the 'awards' for AnyMovie2. All parts of the film were poorly stolen from other modern directors."
```
Output:

```
{
    "JobId": "0b5001e25f62ebb40631a9a1a7fde7b3",
    "JobArn": "arn:aws:comprehend:us-west-2:123456789012:sentiment-detection-job/0b5001e25f62ebb40631a9a1a7fde7b3",
    "JobStatus": "SUBMITTED"
}
```
Contents of output.txt:
