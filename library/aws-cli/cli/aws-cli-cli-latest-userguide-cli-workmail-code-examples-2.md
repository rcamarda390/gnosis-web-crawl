---
title: "Amazon WorkMail examples using AWS CLI: create-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: create-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-3.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: create-resource.

## create-resource

<a name="workmail_CreateResource_cli_topic"></a>

The following code example shows how to use create-resource.

AWS CLI
To create a new resource
The following create-resource example creates a new resource (meeting room) for the specified organization.

```
aws workmail create-resource \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --name {{exampleRoom1}} \
    --type {{ROOM}}
```
Output:

```
{
    "ResourceId": "r-7afe0efbade843a58cdc10251fce992c"
}
```
For more information, see [Adding a resource](https://docs.aws.amazon.com/workmail/latest/adminguide/create_resource.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [CreateResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/create-resource.html) in *AWS CLI Command Reference*.

## create-user

<a name="workmail_CreateUser_cli_topic"></a>

The following code example shows how to use create-user.

AWS CLI
To create a new user
The following create-user example creates a new user.

```
aws workmail create-user \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --name {{exampleName}} \
    --display-name {{exampleDisplayName}} \
    --password {{examplePa$$w0rd}}
```
Output:

```
{
    "UserId": "S-1-1-11-1111111111-2222222222-3333333333-3333"
}
```
For more information, see [Adding a user](https://docs.aws.amazon.com/workmail/latest/adminguide/add_user.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/create-user.html) in *AWS CLI Command Reference*.

## delete-access-control-rule

<a name="workmail_DeleteAccessControlRule_cli_topic"></a>

The following code example shows how to use delete-access-control-rule.

AWS CLI
To delete an access control rule
The following delete-access-control-rule example deletes the specified access control rule from the specified Amazon WorkMail organization.

```
aws workmail delete-access-control-rule \
    --organization-id {{m-n1pq2345678r901st2u3vx45x6789yza}} \
    --name {{"myRule"}}
```
This command produces no output.
For more information, see [Working with Access Control Rules](https://docs.aws.amazon.com/workmail/latest/adminguide/access-rules.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DeleteAccessControlRule](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/delete-access-control-rule.html) in *AWS CLI Command Reference*.

## delete-alias

<a name="workmail_DeleteAlias_cli_topic"></a>

The following code example shows how to use delete-alias.

AWS CLI
To delete an alias
The following delete-alias example deletes the alias for the specified entity (user or group).

```
aws workmail delete-alias \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}} \
    --alias {{exampleAlias@site.awsapps.com}}
```
This command produces no output.
For more information, see [Managing user aliases](https://docs.aws.amazon.com/workmail/latest/adminguide/managing_users.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DeleteAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/delete-alias.html) in *AWS CLI Command Reference*.

## delete-group

<a name="workmail_DeleteGroup_cli_topic"></a>

The following code example shows how to use delete-group.

AWS CLI
To delete an existing group
The following delete-group example deletes an existing group from Amazon WorkMail.

```
aws workmail delete-group \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --group-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}}
```
This command produces no output.
For more information, see [Deleting a group](https://docs.aws.amazon.com/workmail/latest/adminguide/delete-group.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DeleteGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/delete-group.html) in *AWS CLI Command Reference*.
