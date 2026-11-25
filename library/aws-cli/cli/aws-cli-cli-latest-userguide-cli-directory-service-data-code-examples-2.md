---
title: "Directory Service Data examples using AWS CLI: delete-user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Directory Service Data examples using AWS CLI: delete-user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples-3.md
---

# Directory Service Data examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Directory Service Data examples using AWS CLI: delete-user.

## delete-user

<a name="directory-service-data_DeleteUser_cli_topic"></a>

The following code example shows how to use delete-user.

AWS CLI
To delete a user
The following delete-user example deletes the specified user from the specified directory.

```
aws ds-data delete-user \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{john.doe}}'
```
This command produces no output.
For more information, see [Deleting an AWS Managed Microsoft AD user](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_delete_user.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [DeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/delete-user.html) in *AWS CLI Command Reference*.

## describe-group

<a name="directory-service-data_DescribeGroup_cli_topic"></a>

The following code example shows how to use describe-group.

AWS CLI
To list details of a group
The following describe-group example gets information for the specified group in the specified directory.

```
aws ds-data describe-group \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{sales}}'
```
Output:

```
{
    "DirectoryId": "d-1234567890",
    "DistinguishedName": "CN=sales,OU=Users,OU=CORP,DC=corp,DC=example,DC=com",
    "GroupScope": "Global",
    "GroupType": "Security",
    "Realm": "corp.example.com",
    "SAMAccountName": "sales",
    "SID": "S-1-2-34-5567891234-5678912345-67891234567-8912"
}
```
For more information, see [Viewing and updating an AWS Managed Microsoft AD group's details](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_group.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [DescribeGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/describe-group.html) in *AWS CLI Command Reference*.

## describe-user

<a name="directory-service-data_DescribeUser_cli_topic"></a>

The following code example shows how to use describe-user.

AWS CLI
To list information for a user
The following describe-user example gets information for the specified user in the specified directory.

```
aws ds-data describe-user \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{john.doe}}'
```
Output:

```
{
    "DirectoryId": "d-1234567890",
    "DistinguishedName": "CN=john.doe,OU=Users,OU=CORP,DC=corp,DC=example,DC=com",
    "Enabled": false,
    "Realm": "corp.example.com",
    "SAMAccountName": "john.doe",
    "SID": "S-1-2-34-5678901234-5678901234-5678910123-4567",
    "UserPrincipalName": "john.doe@CORP.EXAMPLE.COM"
}
```
For more information, see [Viewing and updating an AWS Managed Microsoft AD user](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_user.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [DescribeUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/describe-user.html) in *AWS CLI Command Reference*.

## disable-user

<a name="directory-service-data_DisableUser_cli_topic"></a>

The following code example shows how to use disable-user.

AWS CLI
To disable a user
The following disable-user example disables the specified user in the specified directory.

```
aws ds-data disable-user \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{john.doe}}'
```
This command produces no output.
For more information, see [Disabling an AWS Managed Microsoft AD user](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_disable_user.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [DisableUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/disable-user.html) in *AWS CLI Command Reference*.
