---
title: "WorkDocs examples using AWS CLI: get-resources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI: get-resources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-12.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI: get-resources.

## get-resources

<a name="workdocs_GetResources_cli_topic"></a>

The following code example shows how to use get-resources.

AWS CLI
To retrieve shared resources
The following get-resources example retrieves the resources shared with the specified Amazon WorkDocs user.

```
aws workdocs get-resources \
    --user-id {{"S-1-1-11-1111111111-2222222222-3333333333-3333"}} \
    --collection-type {{SHARED_WITH_ME}}
```
Output:

```
{
"Folders": [],
"Documents": []
}
```
+  For API details, see [GetResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/get-resources.html) in *AWS CLI Command Reference*.

## initiate-document-version-upload

<a name="workdocs_InitiateDocumentVersionUpload_cli_topic"></a>

The following code example shows how to use initiate-document-version-upload.

AWS CLI
To initiate a document version upload
The following initiate-document-version-upload example creates a new document object and version object.

```
aws workdocs initiate-document-version-upload \
    --name {{exampledocname}} \
    --parent-folder-id {{eacd546d952531c633452ed67cac23161aa0d5df2e8061223a59e8f67e7b6189}}
```
Output:

## initiate-document-version-upload (cont. 1)

```
{
    "Metadata": {
        "Id": "feaba64d4efdf271c2521b60a2a44a8f057e84beaabbe22f01267313209835f2",
        "CreatorId": "S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c",
        "ParentFolderId": "eacd546d952531c633452ed67cac23161aa0d5df2e8061223a59e8f67e7b6189",
        "CreatedTimestamp": 1536773972.914,
        "ModifiedTimestamp": 1536773972.914,
        "LatestVersionMetadata": {
            "Id": "1536773972914-ddb67663e782e7ce8455ebc962217cf9f9e47b5a9a702e5c84dcccd417da9313",
            "Name": "exampledocname",
            "ContentType": "application/octet-stream",
            "Size": 0,
            "Status": "INITIALIZED",
            "CreatedTimestamp": 1536773972.914,
            "ModifiedTimestamp": 1536773972.914,
            "CreatorId": "arn:aws:iam::123456789012:user/EXAMPLE"
        },
        "ResourceState": "ACTIVE"
    },
    "UploadMetadata": {
        "UploadUrl": "https://gb-us-west-2-prod-doc-source.s3.us-west-2.amazonaws.com/feaba64d4efdf271c2521b60a2a44a8f057e84beaabbe22f01267313209835f2/1536773972914-ddb67663e782e7ce8455ebc962217cf9f9e47b5a9a702e5c84dcccd417da9313?X-Amz-Algorithm=AWS1-ABCD-EFG234&X-Amz-Date=20180912T173932Z&X-Amz-SignedHeaders=content-type%3Bhost%3Bx-amz-server-side-encryption&X-Amz-Expires=899&X-Amz-Credential=AKIAIOSFODNN7EXAMPLE%2F20180912%2Fus-west-2%2Fs3%2Faws1_request&X-Amz-Signature=01Ab2c34d567e8f90123g456hi78j901k2345678l901234mno56pqr78EXAMPLE",
        "SignedHeaders": {
            "Content-Type": "application/octet-stream",
            "x-amz-server-side-encryption": "ABC123"
        }
    }
}
```
+  For API details, see [InitiateDocumentVersionUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/initiate-document-version-upload.html) in *AWS CLI Command Reference*.

## remove-all-resource-permissions

<a name="workdocs_RemoveAllResourcePermissions_cli_topic"></a>

The following code example shows how to use remove-all-resource-permissions.

AWS CLI
To remove all permissions from a specified resource
The following remove-all-resource-permissions example removes all permissions from the specified resource.

```
aws workdocs remove-all-resource-permissions \
    --resource-id {{1ece93e5fe75315c7407c4967918b4fd9da87ddb2a588e67b7fdaf4a98fde678}}
```
This command produces no output.
+  For API details, see [RemoveAllResourcePermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/remove-all-resource-permissions.html) in *AWS CLI Command Reference*.
