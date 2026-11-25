---
title: "Amazon WorkMail examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-2.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon WorkMail.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-delegate-to-resource

<a name="workmail_AssociateDelegateToResource_cli_topic"></a>

The following code example shows how to use associate-delegate-to-resource.

AWS CLI
To add a delegate to a resource
The following associate-delegate-to-resource example adds a delegate to a resource.

```
aws workmail associate-delegate-to-resource \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --resource-id {{r-68bf2d3b1c0244aab7264c24b9217443}} \
    --entity-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
This command produces no output.
For more information, see [Editing resource details](https://docs.aws.amazon.com/workmail/latest/adminguide/edit_resource.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [AssociateDelegateToResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/associate-delegate-to-resource.html) in *AWS CLI Command Reference*.

## associate-member-to-group

<a name="workmail_AssociateMemberToGroup_cli_topic"></a>

The following code example shows how to use associate-member-to-group.

AWS CLI
To add a member to a group
The following associate-member-to-group example adds the specified member to a group.

```
aws workmail associate-member-to-group \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --group-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}} \
    --member-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
This command produces no output.
For more information, see [Adding members to a group](https://docs.aws.amazon.com/workmail/latest/adminguide/add-group-users.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [AssociateMemberToGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/associate-member-to-group.html) in *AWS CLI Command Reference*.

## create-alias

<a name="workmail_CreateAlias_cli_topic"></a>

The following code example shows how to use create-alias.

AWS CLI
To create an alias
The following create-alias example creates an alias for the specified entity (user or group).

```
aws workmail create-alias \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}} \
    --alias {{exampleAlias@site.awsapps.com}}
```
This command produces no output.
For more information, see [Managing group aliases](https://docs.aws.amazon.com/workmail/latest/adminguide/managing_groups.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [CreateAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/create-alias.html) in *AWS CLI Command Reference*.

## create-group

<a name="workmail_CreateGroup_cli_topic"></a>

The following code example shows how to use create-group.

AWS CLI
To create a new group
The following create-group example creates a new group for the specified organization.

```
aws workmail create-group \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --name {{exampleGroup1}}
```
Output:

```
{
    "GroupId": "S-1-1-11-1122222222-2222233333-3333334444-4444"
}
```
For more information, see [Adding a group](https://docs.aws.amazon.com/workmail/latest/adminguide/add_new_group.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [CreateGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/create-group.html) in *AWS CLI Command Reference*.
