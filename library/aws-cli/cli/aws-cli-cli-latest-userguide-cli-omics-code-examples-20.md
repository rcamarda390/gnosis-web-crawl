---
title: "HealthOmics examples using AWS CLI: list-reference-stores"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: list-reference-stores."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-19.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-21.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: list-reference-stores.

## list-reference-stores

<a name="omics_ListReferenceStores_cli_topic"></a>

The following code example shows how to use list-reference-stores.

AWS CLI
To get a list of reference stores
The following list-reference-stores example gets a list of reference stores.

```
aws omics list-reference-stores
```
Output:

```
{
    "referenceStores": [
        {
            "arn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890",
            "creationTime": "2022-11-22T22:13:25.947Z",
            "id": "1234567890",
            "name": "my-ref-store"
        }
    ]
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [ListReferenceStores](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-reference-stores.html) in *AWS CLI Command Reference*.

## list-references

<a name="omics_ListReferences_cli_topic"></a>

The following code example shows how to use list-references.

AWS CLI
To get a list of references
The following list-references example gets a list of genome references for a reference store with id 1234567890.

```
aws omics list-references \
    --reference-store-id {{1234567890}}
```
Output:

```
{
    "references": [
        {
            "arn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890",
            "creationTime": "2022-11-22T22:27:09.033Z",
            "id": "1234567890",
            "md5": "7ff134953dcca8c8997453bbb80b6b5e",
            "name": "assembly-38",
            "referenceStoreId": "1234567890",
            "status": "ACTIVE",
            "updateTime": "2022-11-22T22:27:09.033Z"
        }
    ]
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [ListReferences](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-references.html) in *AWS CLI Command Reference*.

## list-run-groups

<a name="omics_ListRunGroups_cli_topic"></a>

The following code example shows how to use list-run-groups.

AWS CLI
To get a list of run groups
The following list-run-groups example gets a list of run groups.

```
aws omics list-run-groups
```
Output:

```
{
    "items": [
        {
            "arn": "arn:aws:omics:us-west-2:123456789012:runGroup/1234567",
            "creationTime": "2022-12-01T00:58:42.915219Z",
            "id": "1234567",
            "maxCpus": 20,
            "maxDuration": 600,
            "name": "cram-convert"
        }
    ]
}
```
For more information, see [Creating run groups](https://docs.aws.amazon.com/omics/latest/dev/creating-run-groups.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [ListRunGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-run-groups.html) in *AWS CLI Command Reference*.
