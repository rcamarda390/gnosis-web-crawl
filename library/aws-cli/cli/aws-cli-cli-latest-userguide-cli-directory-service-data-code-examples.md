---
title: "Directory Service Data examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Directory Service Data examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples-2.md
---

# Directory Service Data examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Directory Service Data examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Directory Service Data.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## add-group-member

<a name="directory-service-data_AddGroupMember_cli_topic"></a>

The following code example shows how to use add-group-member.

AWS CLI
To add a group member to a directory
The following add-group-member example adds the specified user to the specified group in the specified directory.

```
aws ds-data add-group-member \
    --directory-id {{d-1234567890}} \
    --group-name '{{sales}}' \
    --member-name '{{john.doe}}'
```
This command produces no output.
For more information, see [Adding or removing AWS Managed Microsoft AD members to groups and groups to groups](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_add_remove_user_group.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [AddGroupMember](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/add-group-member.html) in *AWS CLI Command Reference*.

## create-group

<a name="directory-service-data_CreateGroup_cli_topic"></a>

The following code example shows how to use create-group.

AWS CLI
To list the available widgets
The following create-group example creates a group in a specified directory.

```
aws ds-data create-group \
    --directory-id {{d-1234567890}} \
    --sam-account-name {{"sales"}}
```
Output:

```
{
    "DirectoryId": "d-1234567890",
    "SAMAccountName": "sales",
    "SID": "S-1-2-34-5567891234-5678912345-67891234567-8912"
}
```
For more information, see [Creating an AWS Managed Microsoft AD group](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_create_group.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [CreateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/create-group.html) in *AWS CLI Command Reference*.

## create-user

<a name="directory-service-data_CreateUser_cli_topic"></a>

The following code example shows how to use create-user.

AWS CLI
To create a user
The following create-user example creates a user in the specified directory.

```
aws ds-data create-user \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{john.doe}}'
```
Output:

```
{
    "DirectoryId": "d-1234567890",
    "SAMAccountName": "john.doe",
    "SID": "S-1-2-34-5567891234-5678912345-67891234567-8912"
}
```
For more information, see [Creating an AWS Managed Microsoft AD user](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_create_user.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/create-user.html) in *AWS CLI Command Reference*.

## delete-group

<a name="directory-service-data_DeleteGroup_cli_topic"></a>

The following code example shows how to use delete-group.

AWS CLI
To delete a group
The following delete-group example deletes the specified group from the specified directory.

```
aws ds-data delete-group \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{sales}}'
```
This command produces no output.
For more information, see [Deleting an AWS Managed Microsoft AD group](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_delete_group.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [DeleteGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/delete-group.html) in *AWS CLI Command Reference*.
