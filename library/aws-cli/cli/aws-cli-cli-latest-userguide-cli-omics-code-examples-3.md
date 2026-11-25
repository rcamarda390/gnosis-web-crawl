---
title: "HealthOmics examples using AWS CLI: create-annotation-store"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: create-annotation-store."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-4.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: create-annotation-store.

## create-annotation-store

<a name="omics_CreateAnnotationStore_cli_topic"></a>

The following code example shows how to use create-annotation-store.

AWS CLI
Example 1: To create a VCF annotation store
The following create-annotation-store example creates a VCF format annotation store.

```
aws omics create-annotation-store \
    --name {{my_ann_store}} \
    --store-format {{VCF}} \
    --reference {{referenceArn=arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890}}
```
Output:

```
{
    "creationTime": "2022-11-23T22:48:39.226492Z",
    "id": "0a91xmplc71f",
    "name": "my_ann_store",
    "reference": {
        "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890"
    },
    "status": "CREATING",
    "storeFormat": "VCF"
}
```
For more information, see [Creating HealthOmics annotation stores](https://docs.aws.amazon.com/omics/latest/dev/creating-and-managing-annotation-store.html) in the *AWS HealthOmics User Guide*.
Example 2: To create a TSV annotation store
The following create-annotation-store example creates a TSV format annotation store.

```
aws omics create-annotation-store \
    --name {{tsv_ann_store}} \
    --store-format {{TSV}} \
    --reference {{referenceArn=arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890}} \
    --store-options {{file://tsv-store-options.json}}
```
The tsv-store-options.json file configures format options for annotations.
Contents of tsv-store-options.json:

## create-annotation-store (cont. 1)

```
{
    "tsvStoreOptions": {
        "annotationType": "CHR_START_END_ZERO_BASE",
        "formatToHeader": {
            "CHR": "chromosome",
            "START": "start",
            "END": "end"
        },
        "schema": [
            {
                "chromosome": "STRING"
            },
            {
                "start": "LONG"
            },
            {
                "end": "LONG"
            },
            {
                "name": "STRING"
            }
        ]
    }
}
```
Output:

```
{
    "creationTime": "2022-11-30T01:28:08.525586Z",
    "id": "861cxmpl96b0",
    "name": "tsv_ann_store",
    "reference": {
        "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890"
    },
    "status": "CREATING",
    "storeFormat": "TSV",
    "storeOptions": {
        "tsvStoreOptions": {
            "annotationType": "CHR_START_END_ZERO_BASE",
            "formatToHeader": {
                "CHR": "chromosome",
                "END": "end",
                "START": "start"
            },
            "schema": [
                {
                    "chromosome": "STRING"
                },
                {
                    "start": "LONG"
                },
                {
                    "end": "LONG"
                },
                {
                    "name": "STRING"
                }
            ]
        }
    }
}
```
For more information, see [Creating HealthOmics annotation stores](https://docs.aws.amazon.com/omics/latest/dev/creating-and-managing-annotation-store.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CreateAnnotationStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-annotation-store.html) in *AWS CLI Command Reference*.
