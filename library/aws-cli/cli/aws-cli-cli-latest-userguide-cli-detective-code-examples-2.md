---
title: "Detective examples using AWS CLI: create-members (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Detective examples using AWS CLI: create-members (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-3.md
---

# Detective examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Detective examples using AWS CLI: create-members (cont. 1).

## create-members (cont. 1)

```
{
    "Members": [
        {
            "AccountId": "123456789222",
            "AdministratorId": "123456789111",
            "EmailAddress": "mmajor@example.com",
            "GraphArn": "arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899",
            "InvitedTime": "2020-01-24T00:35:07+00:00",
            "MasterId": "123456789111",
            "Status": "INVITED",
            "UpdatedTime": "2020-01-24T00:35:07+00:00"
        },
        {
            "AccountId": "123456789012",
            "AdministratorId": "123456789111",
            "EmailAddress": "jstiles@example.com",
            "GraphArn": "arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899",
            "InvitedTime": "2020-01-24T00:35:07+00:00",
            "MasterId": "123456789111",
            "Status": "VERIFICATION_IN_PROGRESS",
            "UpdatedTime": "2020-01-24T00:35:07+00:00"
        }
    ],
    "UnprocessedAccounts": [ ]
}
```
For more information, see [Inviting individual accounts to a behavior graph](https://docs.aws.amazon.com/detective/latest/userguide/accounts-invited-members-add-individual.html) in the *Amazon Detective User Guide*.
Example 2: To invite member accounts without sending invitation emails
The following create-members example invites two AWS accounts to become member accounts in the behavior graph arn:aws:detective:us-west-2:123456789111:graph:123412341234. For each account, the request provides the AWS account ID and the account root user email address. The member accounts do not receive invitation emails.

```
aws detective create-members \
    --accounts {{AccountId=123456789222,EmailAddress=mmajor@example.com}} {{AccountId=123456789012,EmailAddress=jstiles@example.com}} \
    --graph-arn {{arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899}} \
    --disable-email-notification
```
Output:

## create-members (cont. 2)

```
{
    "Members": [
        {
            "AccountId": "123456789222",
            "AdministratorId": "123456789111",
            "EmailAddress": "mmajor@example.com",
            "GraphArn": "arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899",
            "InvitedTime": "2020-01-24T00:35:07+00:00",
            "MasterId": "123456789111",
            "Status": "INVITED",
            "UpdatedTime": "2020-01-24T00:35:07+00:00"
        },
        {
            "AccountId": "123456789012",
            "AdministratorId": "123456789111",
            "EmailAddress": "jstiles@example.com",
            "GraphArn": "arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899",
            "InvitedTime": "2020-01-24T00:35:07+00:00",
            "MasterId": "123456789111",
            "Status": "VERIFICATION_IN_PROGRESS",
            "UpdatedTime": "2020-01-24T00:35:07+00:00"
        }
    ],
    "UnprocessedAccounts": [ ]
}
```
For more information, see [Inviting individual accounts to a behavior graph](https://docs.aws.amazon.com/detective/latest/userguide/accounts-invited-members-add-individual.html) in the *Amazon Detective User Guide*.
+  For API details, see [CreateMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/create-members.html) in *AWS CLI Command Reference*.

## delete-graph

<a name="detective_DeleteGraph_cli_topic"></a>

The following code example shows how to use delete-graph.

AWS CLI
To disable Detective and delete the behavior graph
The following delete-graph example disables Detective and deletes the specified behavior graph.

```
aws detective delete-graph \
    --graph-arn {{arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899}}
```
This command produces no output.
For more information, see [Disabling Amazon Detective](https://docs.aws.amazon.com/detective/latest/userguide/detective-disabling.html) in the *Amazon Detective Administration Guide*.
+  For API details, see [DeleteGraph](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/delete-graph.html) in *AWS CLI Command Reference*.
