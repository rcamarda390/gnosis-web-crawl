---
title: "Amazon Comprehend Medical examples using AWS CLI: describe-snomedct-inference-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Comprehend Medical examples using AWS CLI: describe-snomedct-inference-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-comprehendmedical-code-examples-4.md
---

# Amazon Comprehend Medical examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_comprehendmedical_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Comprehend Medical examples using AWS CLI: describe-snomedct-inference-job.

## describe-snomedct-inference-job

<a name="comprehendmedical_DescribeSnomedctInferenceJob_cli_topic"></a>

The following code example shows how to use describe-snomedct-inference-job.

AWS CLI
To describe an SNOMED CT inference job
The following describe-snomedct-inference-job example describes the properties of the requested inference job with the specified job-id.

```
aws comprehendmedical describe-snomedct-inference-job \
    --job-id {{"2630034166536cdb52ffa3295a1b00a7"}}
```
Output:

```
{
    "ComprehendMedicalAsyncJobProperties": {
        "JobId": "2630034166536cdb52ffa3295a1b00a7",
        "JobStatus": "COMPLETED",
        "SubmitTime": "2021-12-18T21:20:15.614000+00:00",
        "EndTime": "2021-12-18T21:27:07.350000+00:00",
        "ExpirationTime": "2022-05-16T21:20:15+00:00",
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
}
```
For more information, see [Ontology linking batch analysis](https://docs.aws.amazon.com/comprehend-medical/latest/dev/ontologies-batchapi.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [DescribeSnomedctInferenceJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/describe-snomedct-inference-job.html) in *AWS CLI Command Reference*.

## detect-entities-v2

<a name="comprehendmedical_DetectEntitiesV2_cli_topic"></a>

The following code example shows how to use detect-entities-v2.

AWS CLI
Example 1: To detect entities directly from text
The following detect-entities-v2 example shows the detected entities and labels them according to type, directly from input text.

```
aws comprehendmedical detect-entities-v2 \
    --text {{"Sleeping trouble on present dosage of Clonidine. Severe rash on face and leg, slightly itchy."}}
```
Output:

```
{
    "Entities": [
        {
            "Id": 0,
            "BeginOffset": 38,
            "EndOffset": 47,
            "Score": 0.9942955374717712,
            "Text": "Clonidine",
            "Category": "MEDICATION",
            "Type": "GENERIC_NAME",
            "Traits": []
        }
    ]
}
```
For more information, see [Detect Entities Version 2](https://docs.aws.amazon.com/comprehend/latest/dg/extracted-med-info-V2.html) in the *Amazon Comprehend Medical Developer Guide*.
Example 2: To detect entities from a file path
The following detect-entities-v2 example shows the detected entities and labels them according to type from a file path.

```
aws comprehendmedical detect-entities-v2 \
    --text {{file://medical_entities.txt}}
```
Contents of medical_entities.txt:

```
{
    "Sleeping trouble on present dosage of Clonidine. Severe rash on face and leg, slightly itchy."
}
```
Output:

## detect-entities-v2 (cont. 1)

```
{
    "Entities": [
        {
            "Id": 0,
            "BeginOffset": 38,
            "EndOffset": 47,
            "Score": 0.9942955374717712,
            "Text": "Clonidine",
            "Category": "MEDICATION",
            "Type": "GENERIC_NAME",
            "Traits": []
        }
    ]
}
```
For more information, see [Detect Entities Version 2](https://docs.aws.amazon.com/comprehend-medical/latest/dev/textanalysis-entitiesv2.html) in the *Amazon Comprehend Medical Developer Guide*.
+  For API details, see [DetectEntitiesV2](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/comprehendmedical/detect-entities-v2.html) in *AWS CLI Command Reference*.
