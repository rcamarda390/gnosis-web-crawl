---
title: "Amazon WorkMail examples using AWS CLI: list-resources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: list-resources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-9.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: list-resources.

## list-resources

<a name="workmail_ListResources_cli_topic"></a>

The following code example shows how to use list-resources.

AWS CLI
To retrieve a list of resources
The following list-resources example retrieves summaries of the resources for the specified organization.

```
aws workmail list-resources \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}}
```
Output:

```
{
    "Resources": [
        {
            "Id": "r-7afe0efbade843a58cdc10251fce992c",
            "Name": "exampleRoom1",
            "Type": "ROOM",
            "State": "ENABLED"
        }
    ]
}
```
For more information, see [Viewing a list of resources](https://docs.aws.amazon.com/workmail/latest/adminguide/display_resource.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-resources.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="workmail_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list the tags for a resource
The following list-tags-for-resource example lists the tags for the specified Amazon WorkMail organization.

```
aws workmail list-tags-for-resource \
    --resource-arn {{arn:aws:workmail:us-west-2:123456789012:organization/m-n1pq2345678r901st2u3vx45x6789yza}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "priority",
            "Value": "1"
        }
    ]
}
```
For more information, see [Tagging an Organization](https://docs.aws.amazon.com/workmail/latest/adminguide/org-tag.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## list-users

<a name="workmail_ListUsers_cli_topic"></a>

The following code example shows how to use list-users.

AWS CLI
To retrieve a list of users
The following list-users example retrieves summaries of the users in the specified organization.

```
aws workmail list-users \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}}
```
Output:

```
{
    "Users": [
        {
            "Id": "S-1-1-11-1111111111-2222222222-3333333333-3333",
            "Email": "exampleUser1@site.awsapps.com",
            "Name": "exampleUser1",
            "State": "ENABLED",
            "UserRole": "USER",
            "EnabledDate": 1532459261.827
        },
        {
            "Id": "S-1-1-11-1122222222-2222233333-3333334444-4444",
            "Name": "exampleGuestUser",
            "State": "DISABLED",
            "UserRole": "SYSTEM_USER"
        }
    ]
}
```
For more information, see [Viewing a list of users](https://docs.aws.amazon.com/workmail/latest/adminguide/display_users.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListUsers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-users.html) in *AWS CLI Command Reference*.

## put-access-control-rule

<a name="workmail_PutAccessControlRule_cli_topic"></a>

The following code example shows how to use put-access-control-rule.

AWS CLI
To put a new access control rule
The following put-access-control-rule example denies the specified user access to the specified Amazon WorkMail organization.

```
aws workmail put-access-control-rule \
    --name {{"myRule"}} \
    --effect {{"DENY"}} \
    --description {{"my rule"}} \
    --user-ids {{"S-1-1-11-1111111111-2222222222-3333333333-3333"}} \
    --organization-id {{m-n1pq2345678r901st2u3vx45x6789yza}}
```
This command produces no output.
For more information, see [Working with Access Control Rules](https://docs.aws.amazon.com/workmail/latest/adminguide/access-rules.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [PutAccessControlRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/put-access-control-rule.html) in *AWS CLI Command Reference*.
