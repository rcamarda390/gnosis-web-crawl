---
title: "Detective examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Detective examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-2.md
---

# Detective examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Detective examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Detective.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## accept-invitation

<a name="detective_AcceptInvitation_cli_topic"></a>

The following code example shows how to use accept-invitation.

AWS CLI
To accept an invitation to become a member account in a behavior graph
The following accept-invitation example accepts an invitation to become a member account in behavior graph arn:aws:detective:us-west-2:123456789012:graph:123412341234.

```
aws detective accept-invitation \
    --graph-arn {{arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899}}
```
This command produces no output.
For more information, see [Responding to a behavior graph invitation](https://docs.aws.amazon.com/detective/latest/userguide/member-invitation-response.html) in the *Amazon Detective Administration Guide*.
+  For API details, see [AcceptInvitation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/accept-invitation.html) in *AWS CLI Command Reference*.

## create-graph

<a name="detective_CreateGraph_cli_topic"></a>

The following code example shows how to use create-graph.

AWS CLI
To enable Amazon Detective and create a new behavior graph
The following create-graph example enables Detective for the AWS account that runs the command in the Region where the command is run. A new behavior graph is created that has that account as its administrator account. The command also assigns the value Finance to the Department tag.

```
aws detective create-graph \
    --tags '{{{"Department": "Finance"}}}'
```
Output:

```
{
    "GraphArn": "arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899"
}
```
For more information, see [Enabling Detective](https://docs.aws.amazon.com/detective/latest/userguide/detective-enabling.html) in the *Amazon Detective Administration Guide*.
+  For API details, see [CreateGraph](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/create-graph.html) in *AWS CLI Command Reference*.

## create-members

<a name="detective_CreateMembers_cli_topic"></a>

The following code example shows how to use create-members.

AWS CLI
Example 1: To invite member accounts to a behavior graph
The following create-members example invites two AWS accounts to become member accounts in the behavior graph arn:aws:detective:us-west-2:123456789111:graph:123412341234. For each account, the request provides the AWS account ID and the account root user email address. The request includes a custom message to insert into the invitation email.

```
aws detective create-members \
    --accounts {{AccountId=123456789222,EmailAddress=mmajor@example.com}} {{AccountId=123456789012,EmailAddress=jstiles@example.com}} \
    --graph-arn {{arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899}} \
    --message {{"This is Paul Santos. I need to add your account to the data we use for security investigation in Amazon Detective. If you have any questions, contact me at psantos@example.com."}}
```
Output:
