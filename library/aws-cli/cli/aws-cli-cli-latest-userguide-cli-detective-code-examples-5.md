---
title: "Detective examples using AWS CLI: list-members (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Detective examples using AWS CLI: list-members (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-detective-code-examples-6.md
---

# Detective examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_detective_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Detective examples using AWS CLI: list-members (cont. 1).

## list-members (cont. 1)

```
{
    "MemberDetails": [
        {
            "AccountId": "123456789222",
            "AdministratorId": "123456789111",
            "EmailAddress": "mmajor@example.com",
            "GraphArn": "arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899",
            "InvitedTime": "2020-01-24T00:35:07.000000+00:00",
            "MasterId": "123456789111",
            "Status": "INVITED",
            "UpdatedTime": "2020-01-24T00:35:07.000000+00:00"
        },
        {
            "AccountId": "123456789012",
            "AdministratorId": "123456789111",
            "EmailAddress": "jstiles@example.com",
            "GraphArn": "arn:aws:detective:us-west-2:123456789111:graph:027c7c4610ea4aacaf0b883093cab899",
            "InvitedTime": "2020-01-24T00:35:07.000000+00:00",
            "MasterId": "123456789111",
            "PercentOfGraphUtilization": 2,
            "PercentOfGraphUtilizationUpdatedTime": "2020-04-07T19:30:43.000000+00:00",
            "Status": "ENABLED",
            "UpdatedTime": "2020-01-25T17:35:11.000000+00:00",
            "VolumeUsageInBytes": 200,
            "VolumeUsageUpdatedTime": "2020-04-07T19:30:43.000000+00:00"
        }
    ]
}
```
For more information, see [Viewing the list of accounts](https://docs.aws.amazon.com/detective/latest/userguide/accounts-view-list.html) in the *Amazon Detective Administration Guide*.
+  For API details, see [ListMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/list-members.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="detective_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To retrieve the tags assigned to a behavior graph
The following list-tags-for-resource example returns the tags assigned to the specified behavior graph.

```
aws detective list-tags-for-resource \
    --resource-arn {{arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899}}
```
Output:

```
{
    "Tags": {
        "Department" : "Finance"
    }
}
```
For more information, see [Managing tags for a behavior graph](https://docs.aws.amazon.com/detective/latest/userguide/graph-tags.html) in the *Amazon Detective Administration Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## reject-invitation

<a name="detective_RejectInvitation_cli_topic"></a>

The following code example shows how to use reject-invitation.

AWS CLI
To reject an invitation to become a member account in a behavior graph
The following reject-invitation example rejects an invitation to become a member account in the behavior graph arn:aws:detective:us-west-2:123456789012:graph:123412341234.

```
aws detective reject-invitation \
    --graph-arn {{arn:aws:detective:us-west-2:123456789012:graph:027c7c4610ea4aacaf0b883093cab899}}
```
This command produces no output.
For more information, see [Responding to a behavior graph invitation](https://docs.aws.amazon.com/detective/latest/userguide/member-invitation-response.html) in the *Amazon Detective User Guide*.
+  For API details, see [RejectInvitation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/detective/reject-invitation.html) in *AWS CLI Command Reference*.
