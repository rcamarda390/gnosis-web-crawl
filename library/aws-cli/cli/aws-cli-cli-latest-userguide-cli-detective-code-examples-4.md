---
title: "Detective examples using AWS CLI: list-graphs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Detective examples using AWS CLI: list-graphs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-5.md
---

# Detective examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Detective examples using AWS CLI: list-graphs.

## list-graphs

<a name="detective_ListGraphs_cli_topic"></a>

The following code example shows how to use list-graphs.

AWS CLI
To view a list of behavior graphs that your account is the administrator for
The following list-graphs example retrieves the behavior graphs that the calling account is the administrator for within the current Region.

```
aws detective list-graphs
```
Output:

```
{
    "GraphList": [
        {
            "Arn": "arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899",
            "CreatedTime": "2020-01-22T23:35:11+00:00"
        }
    ]
}
```
For more information, see [Viewing the list of accounts](https://docs.aws.amazon.com/detective/latest/userguide/accounts-view-list.html) in the *Amazon Detective User Guide*.
+  For API details, see [ListGraphs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/list-graphs.html) in *AWS CLI Command Reference*.

## list-invitations

<a name="detective_ListInvitations_cli_topic"></a>

The following code example shows how to use list-invitations.

AWS CLI
To view a list of behavior graphs that an account is a member of or is invited to
The following list-invitations example retrieves the behavior graphs that the calling account has been invited to. The results include only open and accepted invitations. They do not include rejected invitations or removed memberships.

```
aws detective list-invitations
```
Output:

```
{
    "Invitations": [
    {
        "AccountId": "123456789222",
        "AdministratorId": "123456789111",
        "EmailAddress": "mmajor@example.com",
        "GraphArn": "arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899",
        "InvitedTime": "2020-01-24T00:35:07+00:00",
        "MasterId": "123456789111",
        "Status": "INVITED",
        "UpdatedTime": "2020-01-24T00:35:07+00:00"
    }
]
}
```
For more information, see [Viewing your list of behavior graph invitations](https://docs.aws.amazon.com/detective/latest/userguide/member-view-graph-invitations.html) in the *Amazon Detective User Guide*.
+  For API details, see [ListInvitations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/list-invitations.html) in *AWS CLI Command Reference*.

## list-members

<a name="detective_ListMembers_cli_topic"></a>

The following code example shows how to use list-members.

AWS CLI
To list the member accounts in a behavior graph
The following list-members example retrieves the invited and enabled member accounts for the behavior graph arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899. The results do not include member accounts that were removed.

```
aws detective list-members \
    --graph-arn {{arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899}}
```
Output:
