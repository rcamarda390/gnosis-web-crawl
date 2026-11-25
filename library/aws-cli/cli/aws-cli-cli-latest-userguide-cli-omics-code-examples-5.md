---
title: "HealthOmics examples using AWS CLI: create-share"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: create-share."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-6.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: create-share.

## create-share

<a name="omics_CreateShare_cli_topic"></a>

The following code example shows how to use create-share.

AWS CLI
To create a share of a HealthOmics analytics store
The following create-share example shows how to create a share of a HealthOmics analytics store that can be accepted by a subscriber outside the account.

```
aws omics create-share \
    --resource-arn {{"arn:aws:omics:us-west-2:123456789111:variantStore/omics_dev_var_store"}} \
    --principal-subscriber {{"123456789012"}} \
    --share-name {{"my_Share-123"}}
```
Output:

```
{
    "shareId": "495c21bedc889d07d0ab69d710a6841e-dd75ab7a1a9c384fa848b5bd8e5a7e0a",
    "shareName": "my_Share-123",
    "status": "PENDING"
}
```
For more information, see [Cross-acount sharing](https://docs.aws.amazon.com/omics/latest/dev/cross-account-sharing.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CreateShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-share.html) in *AWS CLI Command Reference*.

## create-variant-store

<a name="omics_CreateVariantStore_cli_topic"></a>

The following code example shows how to use create-variant-store.

AWS CLI
To create a variant store
The following create-variant-store example creates a variant store named my_var_store.

```
aws omics create-variant-store \
    --name {{my_var_store}} \
    --reference {{referenceArn=arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890}}
```
Output:

```
{
    "creationTime": "2022-11-23T22:09:07.534499Z",
    "id": "02dexmplcfdd",
    "name": "my_var_store",
    "reference": {
        "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890"
    },
    "status": "CREATING"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [CreateVariantStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-variant-store.html) in *AWS CLI Command Reference*.

## create-workflow

<a name="omics_CreateWorkflow_cli_topic"></a>

The following code example shows how to use create-workflow.

AWS CLI
To create a workflow
The following create-workflow example creates a WDL workflow.

```
aws omics create-workflow \
    --name {{cram-converter}} \
    --engine {{WDL}} \
    --definition-zip {{fileb://workflow-crambam.zip}} \
    --parameter-template {{file://workflow-params.json}}
```
workflow-crambam.zip is a ZIP archive containing a workflow definition. workflow-params.json defines runtime parameters for the workflow.
Contents of workflow-params.json:

```
{
    "ref_fasta": {
        "description": "Reference genome fasta file",
        "optional": false
    },
    "ref_fasta_index": {
        "description": "Index of the reference genome fasta file",
        "optional": false
    },
    "ref_dict": {
        "description": "dictionary file for 'ref_fasta'",
        "optional": false
    },
    "input_cram": {
        "description": "The Cram file to convert to BAM",
        "optional": false
    },
    "sample_name": {
        "description": "The name of the input sample, used to name the output BAM",
        "optional": false
    }
}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:workflow/1234567",
    "id": "1234567",
    "status": "CREATING",
    "tags": {}
}
```
For more information, see [Creating private workflows](https://docs.aws.amazon.com/omics/latest/dev/workflows-setup.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CreateWorkflow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-workflow.html) in *AWS CLI Command Reference*.
