---
title: "HealthOmics examples using AWS CLI: delete-annotation-store-versions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: delete-annotation-store-versions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-7.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: delete-annotation-store-versions.

## delete-annotation-store-versions

<a name="omics_DeleteAnnotationStoreVersions_cli_topic"></a>

The following code example shows how to use delete-annotation-store-versions.

AWS CLI
To delete an annotation store version
The following delete-annotation-store-versions example deletes an annotation store version.

```
aws omics delete-annotation-store-versions \
    --name {{my_annotation_store}} \
    --versions {{my_version}}
```
Output:

```
{
    "errors": []
}
```
For more information, see [Creating new versions of annotation stores](https://docs.aws.amazon.com/omics/latest/dev/annotation-store-versioning.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [DeleteAnnotationStoreVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-annotation-store-versions.html) in *AWS CLI Command Reference*.

## delete-annotation-store

<a name="omics_DeleteAnnotationStore_cli_topic"></a>

The following code example shows how to use delete-annotation-store.

AWS CLI
To delete an annotation store
The following delete-annotation-store example deletes an annotation store named my_vcf_store.

```
aws omics delete-annotation-store \
    --name {{my_vcf_store}}
```
Output:

```
{
    "status": "DELETING"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [DeleteAnnotationStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-annotation-store.html) in *AWS CLI Command Reference*.

## delete-reference-store

<a name="omics_DeleteReferenceStore_cli_topic"></a>

The following code example shows how to use delete-reference-store.

AWS CLI
To delete a reference store
The following delete-reference-store example deletes a reference store with ID 1234567890.

```
aws omics delete-reference-store \
    --id {{1234567890}}
```
This command produces no output.
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [DeleteReferenceStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-reference-store.html) in *AWS CLI Command Reference*.

## delete-reference

<a name="omics_DeleteReference_cli_topic"></a>

The following code example shows how to use delete-reference.

AWS CLI
To delete a reference
The following delete-reference example deletes a reference.

```
aws omics delete-reference \
    --reference-store-id {{1234567890}} \
    --id {{1234567890}}
```
This command produces no output.
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [DeleteReference](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-reference.html) in *AWS CLI Command Reference*.

## delete-run-group

<a name="omics_DeleteRunGroup_cli_topic"></a>

The following code example shows how to use delete-run-group.

AWS CLI
To delete a run group
The following delete-run-group example deletes a run group with ID 1234567.

```
aws omics delete-run-group \
    --id {{1234567}}
```
This command produces no output.
For more information, see [Using HealthOmics run groups](https://docs.aws.amazon.com/omics/latest/dev/creating-run-groups.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [DeleteRunGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-run-group.html) in *AWS CLI Command Reference*.
