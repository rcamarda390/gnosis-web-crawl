---
title: "Amazon Comprehend examples using AWS CLI: stop-sentiment-detection-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend examples using AWS CLI: stop-sentiment-detection-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-57.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehend-code-examples-59.md
---

# Amazon Comprehend examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehend_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend examples using AWS CLI: stop-sentiment-detection-job.

## stop-sentiment-detection-job

<a name="comprehend_StopSentimentDetectionJob_cli_topic"></a>

The following code example shows how to use stop-sentiment-detection-job.

AWS CLI
To stop an asynchronous sentiment detection job
The following stop-sentiment-detection-job example stops an in-progress, asynchronous sentiment detection job. If the current job state is IN_PROGRESS the job is marked for termination and put into the STOP_REQUESTED state. If the job completes before it can be stopped, it is put into the COMPLETED state.

```
aws comprehend stop-sentiment-detection-job \
    --job-id {{123456abcdeb0e11022f22a11EXAMPLE}}
```
Output:

```
{
    "JobId": "123456abcdeb0e11022f22a11EXAMPLE",
    "JobStatus": "STOP_REQUESTED"
}
```
For more information, see [Async analysis for Amazon Comprehend insights](https://docs.aws.amazon.com/comprehend/latest/dg/api-async-insights.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [StopSentimentDetectionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/stop-sentiment-detection-job.html) in *AWS CLI Command Reference*.

## stop-targeted-sentiment-detection-job

<a name="comprehend_StopTargetedSentimentDetectionJob_cli_topic"></a>

The following code example shows how to use stop-targeted-sentiment-detection-job.

AWS CLI
To stop an asynchronous targeted sentiment detection job
The following stop-targeted-sentiment-detection-job example stops an in-progress, asynchronous targeted sentiment detection job. If the current job state is IN_PROGRESS the job is marked for termination and put into the STOP_REQUESTED state. If the job completes before it can be stopped, it is put into the COMPLETED state.

```
aws comprehend stop-targeted-sentiment-detection-job \
    --job-id {{123456abcdeb0e11022f22a11EXAMPLE}}
```
Output:

```
{
    "JobId": "123456abcdeb0e11022f22a11EXAMPLE",
    "JobStatus": "STOP_REQUESTED"
}
```
For more information, see [Async analysis for Amazon Comprehend insights](https://docs.aws.amazon.com/comprehend/latest/dg/api-async-insights.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [StopTargetedSentimentDetectionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/stop-targeted-sentiment-detection-job.html) in *AWS CLI Command Reference*.

## stop-training-document-classifier

<a name="comprehend_StopTrainingDocumentClassifier_cli_topic"></a>

The following code example shows how to use stop-training-document-classifier.

AWS CLI
To stop the training of a document classifier model
The following stop-training-document-classifier example stops the training of a document classifier model while in-progress.

```
aws comprehend stop-training-document-classifier \
    --document-classifier-arn {{arn:aws:comprehend:us-west-2:123456789012:document-classifier/example-classifier}}
```
This command produces no output.
For more information, see [Creating and managing custom models](https://docs.aws.amazon.com/comprehend/latest/dg/manage-models.html) in the *Amazon Comprehend Developer Guide*.
+  For API details, see [StopTrainingDocumentClassifier](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehend/stop-training-document-classifier.html) in *AWS CLI Command Reference*.
