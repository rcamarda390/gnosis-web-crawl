---
title: "WorkDocs examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use WorkDocs examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workdocs-code-examples-2.md
---

# WorkDocs examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workdocs_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use WorkDocs examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with WorkDocs.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## abort-document-version-upload

<a name="workdocs_AbortDocumentVersionUpload_cli_topic"></a>

The following code example shows how to use abort-document-version-upload.

AWS CLI
To stop a document version upload
The following abort-document-version-upload example stops a previously initiated document version upload.

```
aws workdocs abort-document-version-upload \
    --document-id {{feaba64d4efdf271c2521b60a2a44a8f057e84beaabbe22f01267313209835f2}} \
    --version-id {{1536773972914-ddb67663e782e7ce8455ebc962217cf9f9e47b5a9a702e5c84dcccd417da9313}}
```
This command produces no output.
+  For API details, see [AbortDocumentVersionUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/abort-document-version-upload.html) in *AWS CLI Command Reference*.

## activate-user

<a name="workdocs_ActivateUser_cli_topic"></a>

The following code example shows how to use activate-user.

AWS CLI
To activate a user
The following activate-user example activates an inactive user.

```
aws workdocs activate-user \
    --user-id {{"S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c"}}
```
Output:

```
{
    "User": {
        "Id": "S-1-1-11-1111111111-2222222222-3333333333-3333&d-926726012c",
        "Username": "exampleUser",
        "EmailAddress": "exampleUser@site.awsapps.com",
        "GivenName": "Example",
        "Surname": "User",
        "OrganizationId": "d-926726012c",
        "RootFolderId": "75f67c183aa1217409ac87576a45c03a5df5e6d8c51c35c01669970538e86cd0",
        "RecycleBinFolderId": "642b7dd3e60b14204534f3df7b1959e01b5d170f8c2707f410e40a8149120a57",
        "Status": "ACTIVE",
        "Type": "MINIMALUSER",
        "CreatedTimestamp": 1521226107.747,
        "ModifiedTimestamp": 1525297406.462,
        "Storage": {
            "StorageUtilizedInBytes": 0,
            "StorageRule": {
                "StorageAllocatedInBytes": 0,
                "StorageType": "QUOTA"
            }
        }
    }
}
```
+  For API details, see [ActivateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/activate-user.html) in *AWS CLI Command Reference*.

## add-resource-permissions

<a name="workdocs_AddResourcePermissions_cli_topic"></a>

The following code example shows how to use add-resource-permissions.

AWS CLI
To add permissions for a resource
The following add-resource-permissions example adds permissions to the resource for the specified principals.

```
aws workdocs add-resource-permissions \
    --resource-id {{d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65}} \
    --principals {{Id=anonymous,Type=ANONYMOUS,Role=VIEWER}}
```
Output:

```
{
    "ShareResults": [
        {
            "PrincipalId": "anonymous",
            "Role": "VIEWER",
            "Status": "SUCCESS",
            "ShareId": "d90d93c1fe44bad0c8471e973ebaab339090401a95e777cffa58e977d2983b65",
            "StatusMessage": ""
        }
    ]
}
```
+  For API details, see [AddResourcePermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workdocs/add-resource-permissions.html) in *AWS CLI Command Reference*.
