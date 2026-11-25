---
title: "WorkDocs examples using AWS CLI: delete-custom-metadata"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI: delete-custom-metadata."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-5.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI: delete-custom-metadata.

## delete-custom-metadata

<a name="workdocs_DeleteCustomMetadata_cli_topic"></a>

The following code example shows how to use delete-custom-metadata.

AWS CLI
To delete custom metadata from a resource
The following delete-custom-metadata example deletes all custom metadata from the specified resource.

```
aws workdocs delete-custom-metadata \
    --resource-id {{d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65}} \
    --delete-all
```
This command produces no output.
+  For API details, see [DeleteCustomMetadata](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/delete-custom-metadata.html) in *AWS CLI Command Reference*.

## delete-document

<a name="workdocs_DeleteDocument_cli_topic"></a>

The following code example shows how to use delete-document.

AWS CLI
To delete a document
The following delete-document example deletes the specified document.

```
aws workdocs delete-document \
    --document-id {{b83ed5e5b167b65ef69de9d597627ff1a0d4f07a45e67f1fab7d26b54427de0a}}
```
This command produces no output.
+  For API details, see [DeleteDocument](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/delete-document.html) in *AWS CLI Command Reference*.

## delete-folder-contents

<a name="workdocs_DeleteFolderContents_cli_topic"></a>

The following code example shows how to use delete-folder-contents.

AWS CLI
To delete the contents of a folder
The following delete-folder-contents example deletes the contents of the specified folder.

```
aws workdocs delete-folder-contents \
    --folder-id {{26fa8aa4ba2071447c194f7b150b07149dbdb9e1c8a301872dcd93a4735ce65d}}
```
This command produces no output.
+  For API details, see [DeleteFolderContents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/delete-folder-contents.html) in *AWS CLI Command Reference*.

## delete-folder

<a name="workdocs_DeleteFolder_cli_topic"></a>

The following code example shows how to use delete-folder.

AWS CLI
To delete a folder
The following delete-folder example deletes the specified folder.

```
aws workdocs delete-folder \
    --folder-id {{26fa8aa4ba2071447c194f7b150b07149dbdb9e1c8a301872dcd93a4735ce65d}}
```
This command produces no output.
+  For API details, see [DeleteFolder](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/delete-folder.html) in *AWS CLI Command Reference*.

## delete-labels

<a name="workdocs_DeleteLabels_cli_topic"></a>

The following code example shows how to use delete-labels.

AWS CLI
To delete labels
The following delete-labels example deletes the specified labels from a document.

```
aws workdocs delete-labels \
    --resource-id {{d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65}} \
    --labels {{"documents"}} {{"examples"}}
```
This command produces no output.
+  For API details, see [DeleteLabels](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/delete-labels.html) in *AWS CLI Command Reference*.

## delete-notification-subscription

<a name="workdocs_DeleteNotificationSubscription_cli_topic"></a>

The following code example shows how to use delete-notification-subscription.

AWS CLI
To delete a notification subscription
The following delete-notification-subscription example deletes the specified notification subscription.

```
aws workdocs delete-notification-subscription \
    --subscription-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --organization-id {{d-123456789c}}
```
This command produces no output.
+  For API details, see [DeleteNotificationSubscription](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/delete-notification-subscription.html) in *AWS CLI Command Reference*.
