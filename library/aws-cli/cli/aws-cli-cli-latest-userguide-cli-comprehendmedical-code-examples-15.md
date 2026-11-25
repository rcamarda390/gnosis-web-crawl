---
title: "Amazon Comprehend Medical examples using AWS CLI: stop-icd10-cm-inference-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend Medical examples using AWS CLI: stop-icd10-cm-inference-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-14.md
---

# Amazon Comprehend Medical examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend Medical examples using AWS CLI: stop-icd10-cm-inference-job.

## stop-icd10-cm-inference-job

<a name="comprehendmedical_StopIcd10CmInferenceJob_cli_topic"></a>

The following code example shows how to use stop-icd10-cm-inference-job.

AWS CLI
To stop an ICD-10-CM inference job
The following stop-icd10-cm-inference-job example stops an ICD-10-CM inference batch analysis job.

```
aws comprehendmedical stop-icd10-cm-inference-job \
    --job-id {{"4750034166536cdb52ffa3295a1b00a3"}}
```
Output:

```
{
    "JobId": "4750034166536cdb52ffa3295a1b00a3"
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StopIcd10CmInferenceJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/stop-icd10-cm-inference-job.html) in *AWS CLI Command Reference*.

## stop-phi-detection-job

<a name="comprehendmedical_StopPhiDetectionJob_cli_topic"></a>

The following code example shows how to use stop-phi-detection-job.

AWS CLI
To stop a protected health information (PHI) detection job
The following stop-phi-detection-job example stops an asynchronous protected health information (PHI) detection job.

```
aws comprehendmedical stop-phi-detection-job \
    --job-id {{"4750034166536cdb52ffa3295a1b00a3"}}
```
Output:

```
{
    "JobId": "ab9887877365fe70299089371c043b96"
}
```
For more information, see [Batch APIs](https://docs.aws.amazon.com/comprehend-medical/latest/dev/textanalysis-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StopPhiDetectionJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/stop-phi-detection-job.html) in *AWS CLI Command Reference*.

## stop-rx-norm-inference-job

<a name="comprehendmedical_StopRxNormInferenceJob_cli_topic"></a>

The following code example shows how to use stop-rx-norm-inference-job.

AWS CLI
To stop an RxNorm inference job
The following stop-rx-norm-inference-job example stops an ICD-10-CM inference batch analysis job.

```
aws comprehendmedical stop-rx-norm-inference-job \
    --job-id {{"eg8199877365fc70299089371c043b96"}}
```
Output:

```
{
    "JobId": "eg8199877365fc70299089371c043b96"
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StopRxNormInferenceJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/stop-rx-norm-inference-job.html) in *AWS CLI Command Reference*.

## stop-snomedct-inference-job

<a name="comprehendmedical_StopSnomedctInferenceJob_cli_topic"></a>

The following code example shows how to use stop-snomedct-inference-job.

AWS CLI
To stop a SNOMED CT inference job
The following stop-snomedct-inference-job example stops a SNOMED CT inference batch analysis job.

```
aws comprehendmedical stop-snomedct-inference-job \
    --job-id {{"8750034166436cdb52ffa3295a1b00a1"}}
```
Output:

```
{
    "JobId": "8750034166436cdb52ffa3295a1b00a1"
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [StopSnomedctInferenceJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/stop-snomedct-inference-job.html) in *AWS CLI Command Reference*.
