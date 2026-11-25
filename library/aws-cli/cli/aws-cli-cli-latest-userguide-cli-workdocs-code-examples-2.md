---
title: "WorkDocs examples using AWS CLI: create-comment"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI: create-comment."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-3.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI: create-comment.

## create-comment

<a name="workdocs_CreateComment_cli_topic"></a>

The following code example shows how to use create-comment.

AWS CLI
To add a new comment
The following create-comment example adds a new comment to the specified document version.

```
aws workdocs create-comment \
    --document-id {{15df51e0335cfcc6a2e4de9dd8be9f22ee40545ad9176f54758dcf903be982d3}} \
    --version-id {{1521672507741-9f7df0ea5dd0b121c4f3564a0c7c0b4da95cd12c635d3c442af337a88e297920}} \
    --text {{"This is a comment."}}
```
Output:

```
{
    "Comment": {
        "CommentId": "1534799058197-c7f5c84de9115875bbca93e0367bbebac609541d461636b760849b88b1609dd5",
        "ThreadId": "1534799058197-c7f5c84de9115875bbca93e0367bbebac609541d461636b760849b88b1609dd5",
        "Text": "This is a comment.",
        "Contributor": {
            "Id": "arn:aws:iam::123456789012:user/exampleUser",
            "Username": "exampleUser",
            "GivenName": "Example",
            "Surname": "User",
            "Status": "ACTIVE"
        },
        "CreatedTimestamp": 1534799058.197,
        "Status": "PUBLISHED",
        "Visibility": "PUBLIC"
    }
}
```
+  For API details, see [CreateComment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/create-comment.html) in *AWS CLI Command Reference*.

## create-custom-metadata

<a name="workdocs_CreateCustomMetadata_cli_topic"></a>

The following code example shows how to use create-custom-metadata.

AWS CLI
To create custom metadata
The following create-custom-metadata example creates custom metadata for the specified document.

```
aws workdocs create-custom-metadata \
    --resource-id {{d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65}} \
    --custom-metadata {{KeyName1=example,KeyName2=example2}}
```
This command produces no output.
+  For API details, see [CreateCustomMetadata](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/create-custom-metadata.html) in *AWS CLI Command Reference*.

## create-folder

<a name="workdocs_CreateFolder_cli_topic"></a>

The following code example shows how to use create-folder.

AWS CLI
To create a folder
The following create-folder example creates a folder.

```
aws workdocs create-folder \
    --name {{documents}} \
    --parent-folder-id {{1ece93e5fe75315c7407c4967918b4fd9da87ddb2a588e67b7fdaf4a98fde678}}
```
Output:

```
{
    "Metadata": {
        "Id": "50893c0af679524d1a0e0651130ed6d073e1a05f95bd12c42dcde5d35634ed08",
        "Name": "documents",
        "CreatorId": "S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c",
        "ParentFolderId": "1ece93e5fe75315c7407c4967918b4fd9da87ddb2a588e67b7fdaf4a98fde678",
        "CreatedTimestamp": 1534450467.622,
        "ModifiedTimestamp": 1534450467.622,
        "ResourceState": "ACTIVE",
        "Signature": "",
        "Size": 0,
        "LatestVersionSize": 0
    }
}
```
+  For API details, see [CreateFolder](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/create-folder.html) in *AWS CLI Command Reference*.

## create-labels

<a name="workdocs_CreateLabels_cli_topic"></a>

The following code example shows how to use create-labels.

AWS CLI
To create labels
The following create-labels example creates a series of labels for a document.

```
aws workdocs create-labels \
    --resource-id {{d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65}} \
    --labels {{"documents"}} {{"examples"}} {{"my_documents"}}
```
This command produces no output.
+  For API details, see [CreateLabels](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/create-labels.html) in *AWS CLI Command Reference*.
