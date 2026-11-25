---
title: "HealthOmics examples using AWS CLI: list-annotation-store-versions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: list-annotation-store-versions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-17.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: list-annotation-store-versions.

## list-annotation-store-versions

<a name="omics_ListAnnotationStoreVersions_cli_topic"></a>

The following code example shows how to use list-annotation-store-versions.

AWS CLI
To list all the versions of an annotation store.
The following list-annotation-store-versions example lists all versions that exist of an annotation store.

```
aws omics list-annotation-store-versions \
    --name {{my_annotation_store}}
```
Output:

```
{
    "annotationStoreVersions": [
        {
            "storeId": "4934045d1c6d",
            "id": "2a3f4a44aa7b",
            "status": "CREATING",
            "versionArn": "arn:aws:omics:us-west-2:123456789012:annotationStore/my_annotation_store/version/my_version_2",
            "name": "my_annotation_store",
            "versionName": "my_version_2",
            "creationTime": "2023-07-21T17:20:59.380043+00:00",
            "versionSizeBytes": 0
        },
        {
            "storeId": "4934045d1c6d",
            "id": "4934045d1c6d",
            "status": "ACTIVE",
            "versionArn": "arn:aws:omics:us-west-2:123456789012:annotationStore/my_annotation_store/version/my_version_1",
            "name": "my_annotation_store",
            "versionName": "my_version_1",
            "creationTime": "2023-07-21T17:15:49.251040+00:00",
            "updateTime": "2023-07-21T17:15:56.434223+00:00",
            "statusMessage": "",
            "versionSizeBytes": 0
        }
    ]
}
```
For more information, see [Creating new versions of annotation stores](https://docs.aws.amazon.com/omics/latest/dev/annotation-store-versioning.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [ListAnnotationStoreVersions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-annotation-store-versions.html) in *AWS CLI Command Reference*.

## list-annotation-stores

<a name="omics_ListAnnotationStores_cli_topic"></a>

The following code example shows how to use list-annotation-stores.

AWS CLI
To get a list of annotation stores
The following list-annotation-stores example gets a list of annotation stores.

```
aws omics list-annotation-stores
```
Output:

```
{
    "annotationStores": [
        {
            "creationTime": "2022-11-23T22:48:39.226492Z",
            "id": "0a91xmplc71f",
            "name": "my_ann_store",
            "reference": {
                "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890"
            },
            "status": "ACTIVE",
            "statusMessage": "",
            "storeArn": "arn:aws:omics:us-west-2:123456789012:annotationStore/my_ann_store",
            "storeFormat": "VCF",
            "storeSizeBytes": 0,
            "updateTime": "2022-11-23T22:53:27.372840Z"
        }
    ]
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [ListAnnotationStores](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-annotation-stores.html) in *AWS CLI Command Reference*.

## list-multipart-read-set-uploads

<a name="omics_ListMultipartReadSetUploads_cli_topic"></a>

The following code example shows how to use list-multipart-read-set-uploads.

AWS CLI
To list all multipart read set uploads and their statuses.
The following list-multipart-read-set-uploads example lists all multipart read set uploads and their statuses.

```
aws omics list-multipart-read-set-uploads \
    --sequence-store-id {{0123456789}}
```
Output:
