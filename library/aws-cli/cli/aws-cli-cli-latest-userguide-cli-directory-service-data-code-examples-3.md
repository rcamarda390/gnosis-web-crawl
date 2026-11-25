---
title: "Directory Service Data examples using AWS CLI: list-group-members"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Directory Service Data examples using AWS CLI: list-group-members."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-directory-service-data-code-examples-4.md
---

# Directory Service Data examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_directory-service-data_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Directory Service Data examples using AWS CLI: list-group-members.

## list-group-members

<a name="directory-service-data_ListGroupMembers_cli_topic"></a>

The following code example shows how to use list-group-members.

AWS CLI
To list a directory's group members
The following list-group-members example lists the group members for the specified group in the specified directory.

```
aws ds-data list-group-members \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{sales}}'
```
Output:

```
{
    "Members": [
        {
            "MemberType": "USER",
            "SAMAccountName": "Jane Doe",
            "SID": "S-1-2-34-5678901234-5678901234-5678910123-4568"
        },
        {
            "MemberType": "USER",
            "SAMAccountName": "John Doe",
            "SID": "S-1-2-34-5678901234-5678901234-5678910123-4569"
        }
    ],
    "DirectoryId": "d-1234567890",
    "MemberRealm": "corp.example.com",
    "Realm": "corp.example.com"
}
```
For more information, see [Viewing and updating an AWS Managed Microsoft AD group's details](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_group.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [ListGroupMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/list-group-members.html) in *AWS CLI Command Reference*.

## list-groups-for-member

<a name="directory-service-data_ListGroupsForMember_cli_topic"></a>

The following code example shows how to use list-groups-for-member.

AWS CLI
To list a directory's group membership
The following list-groups-for-member example lists group membership for the specified user in the specified directory.

```
aws ds-data list-groups-for-member \
    --directory-id {{d-1234567890}} \
    --sam-account-name '{{john.doe}}'
```
Output:

```
{
    "Groups": [
        {
            "GroupScope": "Global",
            "GroupType": "Security",
            "SAMAccountName": "Domain Users",
            "SID": "S-1-2-34-5678901234-5678901234-5678910123-4567"
        }
    ],
    "DirectoryId": "d-1234567890",
    "MemberRealm": "corp.example.com",
    "Realm": "corp.example.com"
}
```
For more information, see [Viewing and updating an AWS Managed Microsoft AD user](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_view_update_user.html) in the *AWS Directory Service Administration Guide*.
+  For API details, see [ListGroupsForMember](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/directory-service-data/list-groups-for-member.html) in *AWS CLI Command Reference*.

## list-groups

<a name="directory-service-data_ListGroups_cli_topic"></a>

The following code example shows how to use list-groups.

AWS CLI
To list a directory's groups
The following list-groups example lists groups in the specified directory.

```
aws ds-data list-groups \
    --directory-id {{d-1234567890}}
```
Output:
