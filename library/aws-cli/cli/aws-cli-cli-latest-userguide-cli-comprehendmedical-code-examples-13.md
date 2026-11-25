---
title: "Amazon Comprehend Medical examples using AWS CLI: list-snomedct-inference-jobs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend Medical examples using AWS CLI: list-snomedct-inference-jobs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-14.md
---

# Amazon Comprehend Medical examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend Medical examples using AWS CLI: list-snomedct-inference-jobs.

## list-snomedct-inference-jobs

<a name="comprehendmedical_ListSnomedctInferenceJobs_cli_topic"></a>

The following code example shows how to use list-snomedct-inference-jobs.

AWS CLI
To list all SNOMED CT inference jobs
The following list-snomedct-inference-jobs example returns a list of current asynchronous SNOMED CT batch inference jobs.

```
aws comprehendmedical list-snomedct-inference-jobs
```
Output:

```
{
    "ComprehendMedicalAsyncJobPropertiesList": [
        {
            "JobId": "5780034166536cdb52ffa3295a1b00a7",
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
            "ModelVersion":  "0.1.0"
        }
    ]
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [ListSnomedctInferenceJobs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/list-snomedct-inference-jobs.html) in *AWS CLI Command Reference*.

## start-entities-detection-v2-job

<a name="comprehendmedical_StartEntitiesDetectionV2Job_cli_topic"></a>

The following code example shows how to use start-entities-detection-v2-job.

AWS CLI
To start an entities detection job
The following start-entities-detection-v2-job example starts an asynchronous entity detection job.

```
aws comprehendmedical start-entities-detection-v2-job \
    --input-data-config {{"S3Bucket=comp-med-input"}} \
    --output-data-config {{"S3Bucket=comp-med-output"}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/ComprehendMedicalBatchProcessingRole}} \
    --language-code {{en}}
```
Output:

```
{
    "JobId": "ab9887877365fe70299089371c043b96"
}
```
For more information, see [Batch APIs](https://docs.aws.amazon.com/comprehend-medical/latest/dev/textanalysis-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StartEntitiesDetectionV2Job](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/start-entities-detection-v2-job.html) in *AWS CLI Command Reference*.

## start-icd10-cm-inference-job

<a name="comprehendmedical_StartIcd10CmInferenceJob_cli_topic"></a>

The following code example shows how to use start-icd10-cm-inference-job.

AWS CLI
To start an ICD-10-CM inference job
The following start-icd10-cm-inference-job example starts an ICD-10-CM inference batch analysis job.

```
aws comprehendmedical start-icd10-cm-inference-job \
    --input-data-config {{"S3Bucket=comp-med-input"}} \
    --output-data-config {{"S3Bucket=comp-med-output"}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/ComprehendMedicalBatchProcessingRole}} \
    --language-code {{en}}
```
Output:

```
{
    "JobId": "ef7289877365fc70299089371c043b96"
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StartIcd10CmInferenceJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/start-icd10-cm-inference-job.html) in *AWS CLI Command Reference*.
