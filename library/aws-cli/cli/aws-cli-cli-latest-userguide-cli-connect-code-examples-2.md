---
title: "Connect Customer examples using AWS CLI: describe-user-hierarchy-structure"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Connect Customer examples using AWS CLI: describe-user-hierarchy-structure."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-connect-code-examples-3.md
---

# Connect Customer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_connect_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Customer examples using AWS CLI: describe-user-hierarchy-structure.

## describe-user-hierarchy-structure

<a name="connect_DescribeUserHierarchyStructure_cli_topic"></a>

The following code example shows how to use describe-user-hierarchy-structure.

AWS CLI
To display the details for a hierarchy structure
The following describe-user-hierarchy-structure example displays the details for the hierarchy structure for the specified Amazon Connect instance.

```
aws connect describe-user-hierarchy-structure \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "HierarchyStructure": {
        "LevelOne": {
            "Id": "12345678-1111-2222-800e-aaabbb555gg",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group-level/1",
            "Name": "Corporation"
        },
        "LevelTwo": {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group-level/2",
            "Name": "Services Division"
        },
        "LevelThree": {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent-group-level/3",
            "Name": "EU Site"
        }
    }
}
```
For more information, see [Set Up Agent Hierarchies](https://docs.aws.amazon.com/connect/latest/adminguide/agent-hierarchy.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DescribeUserHierarchyStructure](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/describe-user-hierarchy-structure.html) in *AWS CLI Command Reference*.

## describe-user

<a name="connect_DescribeUser_cli_topic"></a>

The following code example shows how to use describe-user.

AWS CLI
To display the details for a user
The following describe-user example displays the details for the specified Amazon Connect user.

```
aws connect describe-user \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --instance-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "User": {
        "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Arn": "arn:aws:connect:us-west-2:123456789012:instance/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/agent/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Username": "Jane",
        "IdentityInfo": {
            "FirstName": "Jane",
            "LastName": "Doe",
            "Email": "example.com"
        },
        "PhoneConfig": {
            "PhoneType": "SOFT_PHONE",
            "AutoAccept": false,
            "AfterContactWorkTimeLimit": 0,
            "DeskPhoneNumber": ""
        },
        "DirectoryUserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
        "SecurityProfileIds": [
            "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
        ],
        "RoutingProfileId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
        "Tags": {}
    }
}
```
For more information, see [Manage Users](https://docs.aws.amazon.com/connect/latest/adminguide/manage-users.html) in the *Amazon Connect Administrator Guide*.
+  For API details, see [DescribeUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/connect/describe-user.html) in *AWS CLI Command Reference*.
