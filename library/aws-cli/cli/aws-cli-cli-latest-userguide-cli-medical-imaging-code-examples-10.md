---
title: "HealthImaging examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_medical-imaging_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthImaging examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medical-imaging-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medical-imaging-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-medical-imaging-code-examples-11.md
---

# HealthImaging examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_medical-imaging_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthImaging examples using AWS CLI: untag-resource.

## untag-resource

<a name="medical-imaging_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
Example 1: To untag a data store
The following untag-resource example untags a data store.

```
aws medical-imaging untag-resource \
    --resource-arn {{"arn:aws:medical-imaging:us-west-2:123456789012:datastore/12345678901234567890123456789012"}} \
    --tag-keys '{{["Deployment"]}}'
```
This command produces no output.
Example 2: To untag an image set
The following untag-resource example untags an image set.

```
aws medical-imaging untag-resource \
    --resource-arn {{"arn:aws:medical-imaging:us-west-2:123456789012:datastore/12345678901234567890123456789012/imageset/18f88ac7870584f58d56256646b4d92b"}} \
    --tag-keys '{{["Deployment"]}}'
```
This command produces no output.
For more information, see [Tagging resources with AWS HealthImaging](https://docs.aws.amazon.com/healthimaging/latest/devguide/tagging.html) in the *AWS HealthImaging Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/medical-imaging/untag-resource.html) in *AWS CLI Command Reference*.

## update-image-set-metadata

<a name="medical-imaging_UpdateImageSetMetadata_cli_topic"></a>

The following code example shows how to use update-image-set-metadata.

AWS CLI
Example 1: To insert or update an attribute in image set metadata
The following update-image-set-metadata example inserts or updates an attribute in image set metadata.

```
aws medical-imaging update-image-set-metadata \
    --datastore-id {{12345678901234567890123456789012}} \
    --image-set-id {{ea92b0d8838c72a3f25d00d13616f87e}} \
    --latest-version-id {{1}} \
    --cli-binary-format {{raw-in-base64-out}} \
    --update-image-set-metadata-updates {{file://metadata-updates.json}}
```
Contents of metadata-updates.json:

```
{
    "DICOMUpdates": {
        "updatableAttributes": "{\"SchemaVersion\":1.1,\"Patient\":{\"DICOM\":{\"PatientName\":\"MX^MX\"}}}"
    }
}
```
Output:

```
{
    "latestVersionId": "2",
    "imageSetWorkflowStatus": "UPDATING",
    "updatedAt": 1680042257.908,
    "imageSetId": "ea92b0d8838c72a3f25d00d13616f87e",
    "imageSetState": "LOCKED",
    "createdAt": 1680027126.436,
    "datastoreId": "12345678901234567890123456789012"
}
```
Example 2: To remove an attribute from image set metadata
The following update-image-set-metadata example removes an attribute from image set metadata.

```
aws medical-imaging update-image-set-metadata \
    --datastore-id {{12345678901234567890123456789012}} \
    --image-set-id {{ea92b0d8838c72a3f25d00d13616f87e}} \
    --latest-version-id {{1}} \
    --cli-binary-format {{raw-in-base64-out}} \
    --update-image-set-metadata-updates {{file://metadata-updates.json}}
```
Contents of metadata-updates.json:

```
{
    "DICOMUpdates": {
        "removableAttributes": "{\"SchemaVersion\":1.1,\"Study\":{\"DICOM\":{\"StudyDescription\":\"CHEST\"}}}"
    }
}
```
Output:
