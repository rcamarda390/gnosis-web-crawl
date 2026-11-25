---
title: "Detective examples using AWS CLI: delete-members"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Detective examples using AWS CLI: delete-members."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-4.md
---

# Detective examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Detective examples using AWS CLI: delete-members.

## delete-members

<a name="detective_DeleteMembers_cli_topic"></a>

The following code example shows how to use delete-members.

AWS CLI
To remove member accounts from a behavior graph
The following delete-members example removes two member accounts from the behavior graph arn:aws:detective:us-west-2:123456789111:graph:123412341234. To identify the accounts, the request provides the AWS account IDs.

```
aws detective delete-members \
    --account-ids {{123456789222}} {{123456789012}} \
    --graph-arn {{arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899}}
```
Output:

```
{
    "AccountIds": [ "123456789222", "123456789012" ],
    "UnprocessedAccounts": [ ]
}
```
For more information, see [Removing member accounts from a behavior graph](https://docs.aws.amazon.com/detective/latest/userguide/accounts-invited-remove.html) in the *Amazon Detective User Guide*.
+  For API details, see [DeleteMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/delete-members.html) in *AWS CLI Command Reference*.

## disassociate-membership

<a name="detective_DisassociateMembership_cli_topic"></a>

The following code example shows how to use disassociate-membership.

AWS CLI
To resign membership from a behavior graph
The following disassociate-membership example removes the AWS account that runs the command from the behavior graph arn:aws:detective:us-west-2:123456789012:graph:123412341234.

```
aws detective disassociate-membership \
    --graph-arn {{arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899}}
```
This command produces no output.
For more information, see [Removing your account from a behavior graph](https://docs.aws.amazon.com/detective/latest/userguide/member-remove-self-from-graph.html) in the *Amazon Detective User Guide*.
+  For API details, see [DisassociateMembership](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/disassociate-membership.html) in *AWS CLI Command Reference*.

## get-members

<a name="detective_GetMembers_cli_topic"></a>

The following code example shows how to use get-members.

AWS CLI
To retrieve information about selected behavior graph member accounts
The following get-members example retrieves information about two member accounts in the behavior graph arn:aws:detective:us-west-2:123456789111:graph:123412341234. For the two accounts, the request provides the AWS account IDs.

```
aws detective get-members \
    --account-ids {{123456789222}} {{123456789012}} \
    --graph-arn {{arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899}}
```
Output:

```
{
    "MemberDetails": [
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
            "Status": "INVITED",
            "UpdatedTime": "2020-01-24T00:35:07+00:00"
        }
    ],
    "UnprocessedAccounts": []
}
```
For more information, see [Viewing the list of accounts](https://docs.aws.amazon.com/detective/latest/userguide/accounts-view-list.html) in the *Amazon Detective User Guide*.
+  For API details, see [GetMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/get-members.html) in *AWS CLI Command Reference*.
