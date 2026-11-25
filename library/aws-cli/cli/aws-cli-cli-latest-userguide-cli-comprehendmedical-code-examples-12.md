---
title: "Amazon Comprehend Medical examples using AWS CLI: list-phi-detection-jobs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend Medical examples using AWS CLI: list-phi-detection-jobs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-13.md
---

# Amazon Comprehend Medical examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend Medical examples using AWS CLI: list-phi-detection-jobs.

## list-phi-detection-jobs

<a name="comprehendmedical_ListPhiDetectionJobs_cli_topic"></a>

The following code example shows how to use list-phi-detection-jobs.

AWS CLI
To list protected health information (PHI) detection jobs
The following list-phi-detection-jobs example lists current protected health information (PHI) detection jobs.

```
aws comprehendmedical list-phi-detection-jobs
```
Output:

```
{
    "ComprehendMedicalAsyncJobPropertiesList": [
        {
            "JobId": "4750034166536cdb52ffa3295a1b00a3",
            "JobStatus": "COMPLETED",
            "SubmitTime": "2020-03-19T20:38:37.594000+00:00",
            "EndTime": "2020-03-19T20:45:07.894000+00:00",
            "ExpirationTime": "2020-07-17T20:38:37+00:00",
            "InputDataConfig": {
                "S3Bucket": "comp-med-input",
                "S3Key": ""
            },
            "OutputDataConfig": {
                "S3Bucket": "comp-med-output",
                "S3Key": "123456789012-PHIDetection-4750034166536cdb52ffa3295a1b00a3/"
            },
            "LanguageCode": "en",
            "DataAccessRoleArn": "arn:aws:iam::123456789012:role/ComprehendMedicalBatchProcessingRole",
            "ModelVersion": "PHIModelV20190903"
        }
    ]
}
```
For more information, see [Batch APIs](https://docs.aws.amazon.com/comprehend-medical/latest/dev/textanalysis-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [ListPhiDetectionJobs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/list-phi-detection-jobs.html) in *AWS CLI Command Reference*.

## list-rx-norm-inference-jobs

<a name="comprehendmedical_ListRxNormInferenceJobs_cli_topic"></a>

The following code example shows how to use list-rx-norm-inference-jobs.

AWS CLI
To list all current Rx-Norm inference jobs
The following list-rx-norm-inference-jobs example returns a list of current asynchronous Rx-Norm batch inference jobs.

```
aws comprehendmedical list-rx-norm-inference-jobs
```
Output:

```
{
    "ComprehendMedicalAsyncJobPropertiesList": [
        {
            "JobId": "4980034166536cfb52gga3295a1b00a3",
            "JobStatus": "COMPLETED",
            "SubmitTime": "2020-05-19T20:38:37.594000+00:00",
            "EndTime": "2020-05-19T20:45:07.894000+00:00",
            "ExpirationTime": "2020-09-17T20:38:37+00:00",
            "InputDataConfig": {
                "S3Bucket": "comp-med-input",
                "S3Key": "AKIAIOSFODNN7EXAMPLE"
            },
            "OutputDataConfig": {
                "S3Bucket": "comp-med-output",
                "S3Key": "AKIAIOSFODNN7EXAMPLE"
            },
            "LanguageCode": "en",
            "DataAccessRoleArn": "arn:aws:iam::123456789012:role/ComprehendMedicalBatchProcessingRole",
            "ModelVersion": "0.0.0"
        }
    ]
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [ListRxNormInferenceJobs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/list-rx-norm-inference-jobs.html) in *AWS CLI Command Reference*.
