---
title: "Directory Service Data examples using AWS CLI: search-groups"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Directory Service Data examples using AWS CLI: search-groups."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples-5.md
---

# Directory Service Data examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Directory Service Data examples using AWS CLI: search-groups.

## search-groups

<a name="directory-service-data_SearchGroups_cli_topic"></a>

The following code example shows how to use search-groups.

AWS CLI
To search for a group in a directory
The following search-groups example searches for the specified group in the specified directory.

```
aws ds-data search-groups \
    --directory-id {{d-1234567890}} \
    --search-attributes '{{SamAccountName}}' \
    --search-string '{{sales}}'
```
Output:

```
{
    "Groups": [
        {
            "GroupScope": "Global",
            "GroupType": "Distribution",
            "SAMAccountName": "sales",
            "SID": "S-1-2-34-5678901234-5678901234-5678910123-4567"
        }
    ],
    "DirectoryId": "d-1234567890",
    "Realm": "corp.example.com"
}
```
For more information, see [Viewing and updating an AWS Managed Microsoft AD group's details](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_group.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [SearchGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/search-groups.html) in *AWS CLI Command Reference*.

## search-users

<a name="directory-service-data_SearchUsers_cli_topic"></a>

The following code example shows how to use search-users.

AWS CLI
To search for a user in a directory
The following search-users example searches for the specified user in the specified directory.

```
aws ds-data search-users \
    --directory-id {{d-1234567890}} \
    --search-attributes '{{SamAccountName}}' \
    --search-string '{{john.doe}}'
```
Output:

```
{
    "Users": [
        {
            "Enabled": true,
            "SAMAccountName": "john.doe",
            "SID": "S-1-2-34-5678901234-5678901234-5678910123-4567"
        }
    ],
    "DirectoryId": "d-1234567890",
    "Realm": "corp.example.com"
}
```
For more information, see [Viewing and updating an AWS Managed Microsoft AD user](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_user.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [SearchUsers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/search-users.html) in *AWS CLI Command Reference*.

## update-group

<a name="directory-service-data_UpdateGroup_cli_topic"></a>

The following code example shows how to use update-group.

AWS CLI
To update a group's attribute in a directory
The following update-group example updates the specified attribute for the specified group in the specified directory.

```
aws ds-data update-group \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{sales}}' \
    --update-type '{{REPLACE}}' \
    --group-type '{{Distribution}}'
```
This command produces no output.
For more information, see [Viewing and updating an AWS Managed Microsoft AD group's details](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_group.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [UpdateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/update-group.html) in *AWS CLI Command Reference*.

## update-user

<a name="directory-service-data_UpdateUser_cli_topic"></a>

The following code example shows how to use update-user.

AWS CLI
To update a user's attribute in a directory
The following update-user example updates the specified attribute for the specified user in the specified directory.

```
aws ds-data update-user \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{john.doe}}' \
    --update-type '{{ADD}}' \
    --email-address '{{example.corp.com}}'
```
This command produces no output.
For more information, see [Viewing and updating an AWS Managed Microsoft AD user](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_user.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [UpdateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/update-user.html) in *AWS CLI Command Reference*.
