---
title: "Amazon WorkMail examples using AWS CLI: list-access-control-rules"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: list-access-control-rules."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-7.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: list-access-control-rules.

## list-access-control-rules

<a name="workmail_ListAccessControlRules_cli_topic"></a>

The following code example shows how to use list-access-control-rules.

AWS CLI
To list access control rules
The following list-access-control-rules example lists the access control rules for the specified Amazon WorkMail organization.

```
aws workmail list-access-control-rules \
    --organization-id {{m-n1pq2345678r901st2u3vx45x6789yza}}
```
Output:

```
{
    "Rules": [
        {
            "Name": "default",
            "Effect": "ALLOW",
            "Description": "Default WorkMail Rule",
            "DateCreated": 0.0,
            "DateModified": 0.0
        },
        {
            "Name": "myRule",
            "Effect": "DENY",
            "Description": "my rule",
            "UserIds": [
            "S-1-1-11-1111111111-2222222222-3333333333-3333"
            ],
            "DateCreated": 1581635628.0,
            "DateModified": 1581635628.0
        }
    ]
}
```
For more information, see [Working with Access Control Rules](https://docs.aws.amazon.com/workmail/latest/adminguide/access-rules.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListAccessControlRules](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-access-control-rules.html) in *AWS CLI Command Reference*.

## list-aliases

<a name="workmail_ListAliases_cli_topic"></a>

The following code example shows how to use list-aliases.

AWS CLI
To list aliases for a member
The following list-aliases example lists aliases for the specified member (user or group).

```
aws workmail list-aliases \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
Output:

```
{
    "Aliases": [
        "exampleAlias@site.awsapps.com",
        "exampleAlias1@site.awsapps.com"
    ]
}
```
For more information, see [Managing user aliases](https://docs.aws.amazon.com/workmail/latest/adminguide/managing_users.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListAliases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-aliases.html) in *AWS CLI Command Reference*.

## list-group-members

<a name="workmail_ListGroupMembers_cli_topic"></a>

The following code example shows how to use list-group-members.

AWS CLI
To list group members
The following list-group-members example lists the members of the specified group.

```
aws workmail list-group-members \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --group-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}}
```
Output:

```
{
    "Members": [
        {
            "Id": "S-1-1-11-1111111111-2222222222-3333333333-3333",
            "Name": "exampleUser1",
            "Type": "USER",
            "State": "ENABLED",
            "EnabledDate": 1532459261.827
        }
    ]
}
```
For more information, see [Working with groups](https://docs.aws.amazon.com/workmail/latest/adminguide/groups_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ListGroupMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/list-group-members.html) in *AWS CLI Command Reference*.
