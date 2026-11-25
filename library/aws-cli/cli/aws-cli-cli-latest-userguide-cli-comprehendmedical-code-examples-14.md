---
title: "Amazon Comprehend Medical examples using AWS CLI: start-phi-detection-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend Medical examples using AWS CLI: start-phi-detection-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-15.md
---

# Amazon Comprehend Medical examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend Medical examples using AWS CLI: start-phi-detection-job.

## start-phi-detection-job

<a name="comprehendmedical_StartPhiDetectionJob_cli_topic"></a>

The following code example shows how to use start-phi-detection-job.

AWS CLI
To start a PHI detection job
The following start-phi-detection-job example starts an asynchronous PHI entity detection job.

```
aws comprehendmedical start-phi-detection-job \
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
+  For API details, see [StartPhiDetectionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/start-phi-detection-job.html) in *AWS CLI Command Reference*.

## start-rx-norm-inference-job

<a name="comprehendmedical_StartRxNormInferenceJob_cli_topic"></a>

The following code example shows how to use start-rx-norm-inference-job.

AWS CLI
To start an RxNorm inference job
The following start-rx-norm-inference-job example starts an RxNorm inference batch analysis job.

```
aws comprehendmedical start-rx-norm-inference-job \
    --input-data-config {{"S3Bucket=comp-med-input"}} \
    --output-data-config {{"S3Bucket=comp-med-output"}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/ComprehendMedicalBatchProcessingRole}} \
    --language-code {{en}}
```
Output:

```
{
    "JobId": "eg8199877365fc70299089371c043b96"
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StartRxNormInferenceJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/start-rx-norm-inference-job.html) in *AWS CLI Command Reference*.

## start-snomedct-inference-job

<a name="comprehendmedical_StartSnomedctInferenceJob_cli_topic"></a>

The following code example shows how to use start-snomedct-inference-job.

AWS CLI
To start an SNOMED CT inference job
The following start-snomedct-inference-job example starts a SNOMED CT inference batch analysis job.

```
aws comprehendmedical start-snomedct-inference-job \
    --input-data-config {{"S3Bucket=comp-med-input"}} \
    --output-data-config {{"S3Bucket=comp-med-output"}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/ComprehendMedicalBatchProcessingRole}} \
    --language-code {{en}}
```
Output:

```
{
    "JobId": "dg7289877365fc70299089371c043b96"
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StartSnomedctInferenceJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/start-snomedct-inference-job.html) in *AWS CLI Command Reference*.

## stop-entities-detection-v2-job

<a name="comprehendmedical_StopEntitiesDetectionV2Job_cli_topic"></a>

The following code example shows how to use stop-entities-detection-v2-job.

AWS CLI
To stop an entity detection job
The following stop-entities-detection-v2-job example stops an asynchronous entity detection job.

```
aws comprehendmedical stop-entities-detection-v2-job \
    --job-id {{"ab9887877365fe70299089371c043b96"}}
```
Output:

```
{
    "JobId": "ab9887877365fe70299089371c043b96"
}
```
For more information, see [Batch APIs](https://docs.aws.amazon.com/comprehend-medical/latest/dev/textanalysis-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StopEntitiesDetectionV2Job](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/stop-entities-detection-v2-job.html) in *AWS CLI Command Reference*.
