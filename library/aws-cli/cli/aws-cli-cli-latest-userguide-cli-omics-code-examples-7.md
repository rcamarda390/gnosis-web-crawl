---
title: "HealthOmics examples using AWS CLI: delete-run"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: delete-run."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-8.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: delete-run.

## delete-run

<a name="omics_DeleteRun_cli_topic"></a>

The following code example shows how to use delete-run.

AWS CLI
To delete a workflow run
The following delete-run example deletes a run with ID 1234567.

```
aws omics delete-run \
    --id {{1234567}}
```
This command produces no output.
For more information, see [Delete a run in HealthOmics](https://docs.aws.amazon.com/omics/latest/dev/deleting-runs.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [DeleteRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-run.html) in *AWS CLI Command Reference*.

## delete-sequence-store

<a name="omics_DeleteSequenceStore_cli_topic"></a>

The following code example shows how to use delete-sequence-store.

AWS CLI
To delete a sequence store
The following delete-sequence-store example deletes a sequence store with ID 1234567890.

```
aws omics delete-sequence-store \
    --id {{1234567890}}
```
This command produces no output.
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [DeleteSequenceStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-sequence-store.html) in *AWS CLI Command Reference*.

## delete-share

<a name="omics_DeleteShare_cli_topic"></a>

The following code example shows how to use delete-share.

AWS CLI
To delete a share of HealthOmics analytics data
The following delete-share example deletes a cross-account share of analytics data.

```
aws omics delete-share \
    --share-id {{"495c21bedc889d07d0ab69d710a6841e-dd75ab7a1a9c384fa848b5bd8e5a7e0a"}}
```
Output:

```
{
    "status": "DELETING"
}
```
For more information, see [Cross-account sharing](https://docs.aws.amazon.com/omics/latest/dev/cross-account-sharing.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [DeleteShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-share.html) in *AWS CLI Command Reference*.

## delete-variant-store

<a name="omics_DeleteVariantStore_cli_topic"></a>

The following code example shows how to use delete-variant-store.

AWS CLI
To delete a variant store
The following delete-variant-store example deletes a variant store named my_var_store.

```
aws omics delete-variant-store \
    --name {{my_var_store}}
```
Output:

```
{
    "status": "DELETING"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [DeleteVariantStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-variant-store.html) in *AWS CLI Command Reference*.

## delete-workflow

<a name="omics_DeleteWorkflow_cli_topic"></a>

The following code example shows how to use delete-workflow.

AWS CLI
To delete a workflow
The following delete-workflow example deletes a workflow with ID 1234567.

```
aws omics delete-workflow \
    --id {{1234567}}
```
This command produces no output.
For more information, see [Delete a private workflow](https://docs.aws.amazon.com/omics/latest/dev/delete-private-workflow.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [DeleteWorkflow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/delete-workflow.html) in *AWS CLI Command Reference*.
