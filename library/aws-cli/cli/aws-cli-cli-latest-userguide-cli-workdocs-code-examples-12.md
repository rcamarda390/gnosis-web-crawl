---
title: "WorkDocs examples using AWS CLI: remove-resource-permission"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI: remove-resource-permission."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-13.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI: remove-resource-permission.

## remove-resource-permission

<a name="workdocs_RemoveResourcePermission_cli_topic"></a>

The following code example shows how to use remove-resource-permission.

AWS CLI
To remove permissions from a resource
The following remove-resource-permission example removes permissions from the resource for the specified principal.

```
aws workdocs remove-resource-permission \
    --resource-id {{1ece93e5fe75315c7407c4967918b4fd9da87ddb2a588e67b7fdaf4a98fde678}} \
    --principal-id {{anonymous}}
```
This command produces no output.
+  For API details, see [RemoveResourcePermission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/remove-resource-permission.html) in *AWS CLI Command Reference*.

## update-document-version

<a name="workdocs_UpdateDocumentVersion_cli_topic"></a>

The following code example shows how to use update-document-version.

AWS CLI
To change a document version status to Active
The following update-document-version example changes the status of the document version to Active.

```
aws workdocs update-document-version \
    --document-id {{15df51e0335cfcc6a2e4de9dd8be9f22ee40545ad9176f54758dcf903be982d3}} \
    --version-id {{1521672507741-9f7df0ea5dd0b121c4f3564a0c7c0b4da95cd12c635d3c442af337a88e297920}} \
    --version-status {{ACTIVE}}
```
This command produces no output.
+  For API details, see [UpdateDocumentVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/update-document-version.html) in *AWS CLI Command Reference*.

## update-document

<a name="workdocs_UpdateDocument_cli_topic"></a>

The following code example shows how to use update-document.

AWS CLI
To update a document
The following update-document example updates a document's name and parent folder.

```
aws workdocs update-document \
    --document-id {{15df51e0335cfcc6a2e4de9dd8be9f22ee40545ad9176f54758dcf903be982d3}} \
    --name {{updatedDoc}} \
    --parent-folder-id {{50893c0af679524d1a0e0651130ed6d073e1a05f95bd12c42dcde5d35634ed08}}
```
This command produces no output.
+  For API details, see [UpdateDocument](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/update-document.html) in *AWS CLI Command Reference*.

## update-folder

<a name="workdocs_UpdateFolder_cli_topic"></a>

The following code example shows how to use update-folder.

AWS CLI
To update a folder
The following update-folder example updates a folder's name and parent folder.

```
aws workdocs update-folder \
    --folder-id {{50893c0af679524d1a0e0651130ed6d073e1a05f95bd12c42dcde5d35634ed08}} \
    --name {{exampleFolder1}} \
    --parent-folder-id {{1ece93e5fe75315c7407c4967918b4fd9da87ddb2a588e67b7fdaf4a98fde678}}
```
This command produces no output.
+  For API details, see [UpdateFolder](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/update-folder.html) in *AWS CLI Command Reference*.
