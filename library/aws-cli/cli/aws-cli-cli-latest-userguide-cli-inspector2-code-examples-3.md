---
title: "Amazon Inspector examples using AWS CLI: create-sbom-export"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Inspector examples using AWS CLI: create-sbom-export."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-inspector2-code-examples-4.md
---

# Amazon Inspector examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_inspector2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Inspector examples using AWS CLI: create-sbom-export.

## create-sbom-export

<a name="inspector2_CreateSbomExport_cli_topic"></a>

The following code example shows how to use create-sbom-export.

AWS CLI
To create a software bill of materials (SBOM) report
The following create-sbom-export example creates a software bill of materials (SBOM) report.

```
aws inspector2 create-sbom-export \
    --report-format {{SPDX_2_3}} \
    --resource-filter-criteria '{{ecrRepositoryName=[{comparison="EQUALS",value="debian"}]}}' \
    --s3-destination {{bucketName=inspector-sbom-123456789012,keyPrefix=sbom-key,kmsKeyArn=arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "reportId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
}
```
For more information, see [Exporting SBOMs with Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/sbom-export.html) in the *Amazon Inspector User Guide*.
+  For API details, see [CreateSbomExport](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/create-sbom-export.html) in *AWS CLI Command Reference*.

## delete-assessment-run

<a name="inspector_DeleteAssessmentRun_cli_topic"></a>

The following code example shows how to use delete-assessment-run.

AWS CLI
To delete an assessment run
The following delete-assessment-run example deletes the assessment run with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T/run/0-11LMTAVe.

```
aws inspector delete-assessment-run \
    --assessment-run-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T/run/0-11LMTAVe}}
```
This command produces no output.
+  For API details, see [DeleteAssessmentRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/delete-assessment-run.html) in *AWS CLI Command Reference*.

## delete-assessment-target

<a name="inspector_DeleteAssessmentTarget_cli_topic"></a>

The following code example shows how to use delete-assessment-target.

AWS CLI
To delete an assessment target
The following delete-assessment-target example deletes the assessment target with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq.

```
aws inspector delete-assessment-target \
    --assessment-target-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-0kFIPusq}}
```
This command produces no output.
+  For API details, see [DeleteAssessmentTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/delete-assessment-target.html) in *AWS CLI Command Reference*.

## delete-assessment-template

<a name="inspector_DeleteAssessmentTemplate_cli_topic"></a>

The following code example shows how to use delete-assessment-template.

AWS CLI
To delete an assessment template
The following delete-assessment-template example deletes the assessment template with the ARN of arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T.

```
aws inspector delete-assessment-template \
    --assessment-template-arn {{arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T}}
```
This command produces no output.
+  For API details, see [DeleteAssessmentTemplate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector/delete-assessment-template.html) in *AWS CLI Command Reference*.

## delete-filter

<a name="inspector2_DeleteFilter_cli_topic"></a>

The following code example shows how to use delete-filter.

AWS CLI
To delete a filter
The following delete-filter example deletes a filter.

```
aws inspector2 delete-filter \
    --arn {{"arn:aws:inspector2:us-west-2:123456789012:owner/o-EXAMPLE222/filter/EXAMPLE444444444"}}
```
Output:

```
{
    "arn": "arn:aws:inspector2:us-west-2:123456789012:owner/o-EXAMPLE222/filter/EXAMPLE444444444"
}
```
For more information, see [Filtering Amazon Inspector findings](https://docs.aws.amazon.com/inspector/latest/user/findings-managing-filtering.html) in the *Amazon Inspector User Guide*.
+  For API details, see [DeleteFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/inspector2/delete-filter.html) in *AWS CLI Command Reference*.
